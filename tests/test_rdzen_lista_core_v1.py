"""Walidacja listy członkostwa `core-v1` (pkt 1 kontraktu z `docs/walidacja-rdzenia.md`).

Testy celowo NIE budują listy od zera heurystyką — sprawdzają, że walidator
odrzuca exactly te stany, które kontrakt nazywa zakazanymi: duplikat, admitowany
bez wpisu kandydata, `zamrozona` przy pustej liście, klucz, którego nie ma w
rejestrze, oraz odcisk inny niż wyliczony z rejestru. Ten ostatni jest istotą
punktu 1: przyjęcie wiąże efektywny prompt, wzorzec i rubrykę, więc ich zmiana
musi być wykrywalna, a nie „unieważniona” przez przepisane wpisy.
"""
import copy
import hashlib
import json
import pathlib

import pytest

from localbench.runspec import GRADER_VERSION
from localbench.tasks import build_user_prompt, get_task, get_tasks
from localbench.tasks_version import sygnatura_zadania
from localbench.v3.reference import reference_solution
from tools.rdzen_lista import (AUDYTY, DECYZJE, DOMKNIETE, OBRALNE_Z_POMIARU, PILOTE,
                               SCHEMA, SCIEZKA_LISTY, _chwyt, compute_set_label,
                               podsumowanie, sprawdz)

KLUCZE = ("instr-u-format-liczbowy", "kod-fizzbuzz")


def _wpis(klucz: str) -> dict:
    zad = get_task(klucz)
    sygn = sygnatura_zadania(zad, zad.evaluator)
    return {
        "klucz": klucz,
        "w_rejestrze": True,
        "pilote": ["pilot-test"],
        "rewizja": 1,
        "prompt_efektywny_sha256": hashlib.sha256(
            build_user_prompt(zad).encode("utf-8")).hexdigest(),
        "wzorzec_sha256": hashlib.sha256(
            (reference_solution(zad) or "").encode("utf-8")).hexdigest(),
        "content_sha256": sygn["content"],
        "rubric_sha256": sygn["rubric"],
        "polityka_oceny": GRADER_VERSION,
        "zaleznosci": {"wykonanie": False, "rodzaj": zad.kind or "", "pliki_fixture": []},
        "blokada": [],
    }


def _lista(wpisy, *, status="kandydaci", admitted=(), pomiar=True):
    return {
        "schema": SCHEMA,
        "etykieta_rdzenia": "core-v1",
        "status": status,
        "rejestr_set_label": compute_set_label(),
        "polityka_oceny": GRADER_VERSION,
        "pomiar": {"wykonany": pomiar, "prag": 2 / 3},
        "admitowani": [{"klucz": k} for k in admitted],
        "kandydaci": copy.deepcopy(wpisy),
    }


@pytest.fixture(scope="module")
def wpisy():
    return [_wpis(k) for k in KLUCZE]


def test_zgodna_lista_nie_ma_bledow(wpisy):
    bledy, _ = sprawdz(_lista(wpisy))
    assert bledy == []


def test_duplikat_klucza_jest_bledem(wpisy):
    lista = _lista(wpisy + [copy.deepcopy(wpisy[0])])
    assert any("duplikaty" in b for b in sprawdz(lista)[0])


def test_admitowany_bez_wpisu_kandydata_jest_bledem(wpisy):
    lista = _lista(wpisy[:1], admitted=(KLUCZE[1],))
    assert any("admitowani bez wpisu" in b for b in sprawdz(lista)[0])


def test_status_zamrozona_nie_moze_byc_pusta(wpisy):
    lista = _lista(wpisy, status="zamrozona")
    assert any("pustej" in b for b in sprawdz(lista)[0])


def test_nieznany_status_jest_bledem(wpisy):
    lista = _lista(wpisy, status="zalany")
    assert any("status" in b for b in sprawdz(lista)[0])


@pytest.mark.parametrize("pole", ["prompt_efektywny_sha256", "wzorzec_sha256",
                                  "content_sha256", "rubric_sha256", "polityka_oceny"])
def test_zmiana_kazdego_odcisku_jest_wykrywalna(wpisy, pole):
    """Punkt 1: przyjęcie wiąże prompt, wzorzec, rubrykę i numer polityki oceny."""
    lista = _lista(wpisy)
    wpis = lista["kandydaci"][0]
    wpis[pole] = "0" * 64 if pole != "polityka_oceny" else "inna-polityka"
    bledy, _ = sprawdz(lista)
    assert any(KLUCZE[0] in b and pole in b for b in bledy), (pole, bledy)


def test_klucz_spadly_z_rejestru_jest_bledem(wpisy):
    zepsuty = _lista(wpisy)
    zepsuty["kandydaci"].append({"klucz": "nie-ma-takiego-klucza", "w_rejestrze": True})
    assert any("brak w rejestrze" in b for b in sprawdz(zepsuty)[0])


def test_stary_set_label_to_ostrezenie_nie_blad(wpisy):
    """Między bumpami rejestr jest inny — to oczekiwane, więc nie może czerwienić."""
    lista = _lista(wpisy)
    lista["rejestr_set_label"] = "ts-000000000000"
    bledy, ostrzezenia = sprawdz(lista)
    assert bledy == []
    assert any("rejestr_set_label" in o for o in ostrzezenia)


def test_eksperymentalne_jest_dopelnieniem(wpisy):
    """Punkt 1: `experimental` to dopełnienie listy, nie osobno utrzymany zbiór."""
    dla_adm = _lista(wpisy, admitted=(KLUCZE[0],))
    assert podsumowanie(dla_adm)["eksperymentalne"] == len(get_tasks()) - 1
    assert podsumowanie(_lista(wpisy))["eksperymentalne"] == len(get_tasks())


def test_zamrozony_plik_listy_jest_spojny():
    """Artefakt w repo musi przechodzić własny walidator (brak `--skip`)."""
    assert SCIEZKA_LISTY.exists(), "brak manifest/core-v1.json"
    lista = json.loads(SCIEZKA_LISTY.read_text(encoding="utf-8"))
    assert lista["etykieta_rdzenia"] == "core-v1"
    assert lista["schema"] == SCHEMA
    bledy, ostrzezenia = sprawdz(lista)
    assert bledy == [], bledy
    # Admisji brak → status nie może udawać zamrożonego zestawu.
    if not lista["admitowani"]:
        assert lista["status"] == "kandydaci"
    assert lista["kandydaci"], "lista kandydatów nie może być pusta"
    # Artefakt w repo musi być liczony z pomiarem — bez tego jego blokada jest
    # opisem nagrań, a nie stanu drzewa.
    assert lista.get("pomiar", {}).get("wykonany") is True, \
        "manifest/core-v1.json musi być wygenerowany z pomiarem"


def test_przyjecie_bez_powiazania_jest_bledem(wpisy):
    """Pkt 3: przyjęcie musi wiązać autora, recenzenta, wersję, decyzję i dowody."""
    lista = _lista(wpisy, admitted=(KLUCZE[0],))
    assert any("przyjęcie bez" in b for b in sprawdz(lista)[0])


def test_recenzentem_nie_moze_byc_autor_naprawy(wpisy):
    lista = _lista(wpisy, admitted=(KLUCZE[0],))
    lista["admitowani"][0]["przywiazanie"] = {
        "autor": "osoba-a", "recenzent": "osoba-a", "wersja_recenzji": "v1",
        "decyzja": "przyjęto", "dowody": ["JSONdata/audit_data/przyklad.json"]}
    assert any("recenzentem" in b for b in sprawdz(lista)[0])


def test_poprawnie_uwiazione_przyjecie_przechodzi(wpisy):
    lista = _lista(wpisy, admitted=(KLUCZE[0],))
    lista["admitowani"][0]["przywiazanie"] = {
        "autor": "osoba-a", "recenzent": "osoba-b", "wersja_recenzji": "v1",
        "decyzja": "przyjęto", "dowody": ["JSONdata/audit_data/przyklad.json"]}
    bledy, _ = sprawdz(lista)
    assert bledy == []
    assert podsumowanie(lista)["admitowani"] == 1


# ── blokada musi wynikać z pomiaru na drzewie, nie z nagranego statusu ────────
# Zmierzone: wszystkie 34 przypadki `false_pass` i 25 `false_reject` z nagrań
# pilotażu są na obecnym drzewie zgodne z oczekiwaniem. Artefakt zablokowany na
# samym `status` z pliku ogłaszałby 20-itemowy dug gradra, którego nie ma.


def test_blokada_z_nagrania_bez_rozjazdu_pomiaru_jest_bledem(wpisy):
    lista = _lista(wpisy)
    wpis = lista["kandydaci"][0]
    wpis["blokada"] = ["rozstrzygniecie:off_by_one:false_pass"]
    wpis["rozjezd_nagrania"] = ["rozstrzygniecie:off_by_one:false_pass"]
    wpis["pomiar_przypadki"] = [
        {"id": "off_by_one", "oczekiwane": "below_pass", "score": 0.5, "zgodne": True}]
    assert any("obalona pomiarem" in b for b in sprawdz(lista)[0])


def test_przypadek_niemierzalny_ucciwie_podtrzymuje_blokade(wpisy):
    """Brak podstawy do pomiaru nie może znaczyć „zdrowy gradr"."""
    lista = _lista(wpisy)
    wpis = lista["kandydaci"][0]
    wpis["blokada"] = ["rozstrzygniecie:reference:card_review_disagreement:niezmierzone"]
    wpis["pomiar_przypadki"] = [
        {"id": "inne", "oczekiwane": "below_pass", "score": 0.5, "zgodne": True}]
    assert sprawdz(lista)[0] == []


def test_rozjazd_zmierzony_blokuje_i_jest_spojny(wpisy):
    lista = _lista(wpisy)
    wpis = lista["kandydaci"][0]
    wpis["blokada"] = ["pomiar:off_by_one:below_pass!=1.0"]
    wpis["pomiar_przypadki"] = [
        {"id": "off_by_one", "oczekiwane": "below_pass", "score": 1.0, "zgodne": False}]
    assert sprawdz(lista)[0] == []
    assert podsumowanie(lista)["blokada_z_pomiaru"] == 1


def test_reference_mierzony_przez_reference_solution_a_nie_proze_karty():
    """Karta ma w `reference` prozę recenzenta; pytaniem jest los wzorca zadania."""
    from tools.rdzen_lista import _pomiar, _przypadki, _rozwiaz_przypadek

    przypadki = _przypadki()
    klucz = next(k for k, v in sorted(przypadki.items())
                 if any(p["id"] == "reference" for p in v))
    przyp = next(p for p in przypadki[klucz] if p["id"] == "reference")
    zad = get_task(klucz)
    assert przyp["odpowiedz"] is None, "proza recenzenta nie moze byc przedmiotem oceny"
    assert _rozwiaz_przypadek(przyp, zad) == (reference_solution(zad) or None)
    assert przyp["oczekiwane"] == "pass", "poprzeczka to prog, nie pelny punkt"
    wynik = next((w for w in _pomiar(klucz, zad) if w["id"] == "reference"), None)
    assert wynik is not None and "zgodne" in wynik, "reference musi byc mierzalny"


def test_niezmierzone_nie_moze_dotyczyc_przypadku_z_zadania():
    """`:niezmierzone` przy przypadku rozwiązywalnym ze wzorca = artefakt kłamie."""
    from tools.rdzen_lista import PRZYPADKI_Z_ZADANIA

    lista = json.loads(SCIEZKA_LISTY.read_text(encoding="utf-8"))
    for wpis in lista.get("kandydaci", []):
        for blokada in wpis.get("blokada", []):
            if blokada.endswith(":niezmierzone"):
                case = blokada.split(":")[1]
                assert case not in PRZYPADKI_Z_ZADANIA, (wpis["klucz"], blokada)


def test_bez_pomiaru_kontrola_konsystencji_wylacza_sie(wpisy):
    """`--bez-pomiaru` pozostaje uczciwe: `wykonany: False` wyłącza kontrolę."""
    lista = _lista(wpisy, pomiar=False)
    wpis = lista["kandydaci"][0]
    wpis["blokada"] = ["rozstrzygniecie:false_pass"]
    wpis["pomiar_przypadki"] = [
        {"id": "off_by_one", "oczekiwane": "below_pass", "score": 0.5, "zgodne": True}]
    assert sprawdz(lista)[0] == []


# ── stany decyzji NIE są statusami obalnymi pomiarem ──────────────────────────
# Zmierzone na trzech partiach pilotażu: 20 rozstrzygnięć ma status decyzji
# (`needs_adjudication`, `needs_contract_decision`, `card_review_disagreement`,
# `ambiguous_contract`) i wszystkie 20 mają dziś `zgodne: True` — bo gradr jest
# zgodny z kartą, czyli z tym właśnie, co recenzent kwestionuje. Wcześniejszy kod
# wrzucał je do `rozjezd_nagrania` razem z `false_pass`, więc 8 kandydatów
# świeciło `blokada: []` i było liczonych do `gotowi_do_recenzji`.


def _wpis_z_decyzja(wpis, przypadek="reference", status="needs_contract_decision",
                    werdykt="uncertain"):
    wpis["blokada"] = [f"decyzja:{przypadek}:{status}"]
    wpis["rozjezd_nagrania"] = []
    wpis["pomiar_przypadki"] = [
        {"id": przypadek, "oczekiwane": "pass", "score": 1.0, "zgodne": True}]
    wpis["recenzja_otwarta"] = [
        {"przypadek": przypadek, "status": status, "slepy": werdykt,
         "oczekiwane": "pass", "score": 1.0, "zgodne": True}]
    return wpis


def test_statusu_decyzji_nie_obala_zielony_pomiar(wpisy):
    lista = _lista(wpisy)
    _wpis_z_decyzja(lista["kandydaci"][0])
    assert sprawdz(lista)[0] == []
    licznik = podsumowanie(lista)
    assert licznik["decyzje_otwarte"] == 1
    assert licznik["kandydaci_z_decyzja"] == 1


def test_decyzja_we_etykiecie_obralnej_jest_bledem(wpisy):
    """`false_pass` i `needs_adjudication` to różne rodziny — nie zamiennie."""
    lista = _lista(wpisy)
    lista["kandydaci"][0]["blokada"] = ["rozstrzygniecie:reference:needs_adjudication"]
    assert any("status decyzji" in b for b in sprawdz(lista)[0])


def test_decyzja_w_rozjezdzie_nagrania_jest_bledem(wpisy):
    lista = _lista(wpisy)
    wpis = _wpis_z_decyzja(lista["kandydaci"][0])
    wpis["rozjezd_nagrania"] = ["rozstrzygniecie:reference:needs_contract_decision"]
    assert any("rozjezd_nagrania" in b for b in sprawdz(lista)[0])


def test_recenzja_otwarta_musi_odzwierciedlic_blokady_decyzji(wpisy):
    """Blokada bez lustra w `recenzja_otwarta` — recenzent nie wie, czego dotyczy."""
    lista = _lista(wpisy)
    wpis = lista["kandydaci"][0]
    wpis["blokada"] = ["decyzja:reference:ambiguous_contract"]
    wpis["pomiar_przypadki"] = [
        {"id": "inne", "oczekiwane": "below_pass", "score": 0.5, "zgodne": True}]
    assert any("recenzja_otwarta" in b for b in sprawdz(lista)[0])


def test_kazdy_status_nagra_ma_miejsce_w_jednej_z_trzech_rodzin():
    """Status spoza trzech rodzin musi zatrzymać narzędzie, nie przejść cicho."""
    from tools.rdzen_lista import _wejdz

    spotkane = set()
    for partia in PILOTE:
        for plik in sorted(AUDYTY.glob(f"{partia}-rozstrzygniecia*.json")):
            znalezione = []
            _wejdz(json.loads(plik.read_text(encoding="utf-8")), "status", znalezione)
            spotkane |= {e["status"] for e in znalezione if e.get("status")}
    assert spotkane, "brak statusów w nagraniach — test nic nie sprawdza"
    assert spotkane - (DOMKNIETE | OBRALNE_Z_POMIARU | DECYZJE) == set()


def _szesnastki(node, wynik):
    """Wszystkie napisy 16-hex w dokumencie — bez zakładania kształtu pliku."""
    if isinstance(node, str) and len(node) == 16 and all(c in "0123456789abcdef" for c in node):
        wynik.add(node)
    elif isinstance(node, dict):
        for v in node.values():
            _szesnastki(v, wynik)
    elif isinstance(node, list):
        for v in node:
            _szesnastki(v, wynik)


def test_uchwyt_przypadka_zgadza_sie_z_generatorem_kart():
    """Ślepe recenzje są kluczone uchwytem z `audyt_pilot_rdzenia.py:104`.

    To nie drobiazg: zbieganie warstw po odcisku odpowiedzi dało 175/175 pudel,
    a werdyktu recenzenta, którego nie da się powiązać z przypadkiem, artefakt
    nie może użyć jako dowodu. Test celowo NIE zna kształtu pliku recenzji —
    zbiera wszystkie napisy 16-hex i sprawdza, że każdy jest osiągalny z kart.
    Inaczej powtórzyłby błąd czytnika, który dla partii 25b nie znalazł nic.
    """
    for partia in PILOTE:
        karty_plik = AUDYTY / f"{partia}-karty.json"
        recenzja = sorted(AUDYTY.glob(f"{partia}-slepa-recenzja*.json"))
        if not (karty_plik.exists() and recenzja):
            continue
        osiagalne = set()
        for karta in json.loads(karty_plik.read_text(encoding="utf-8"))["cards"]:
            for case in karta["cases"]:
                osiagalne.add(_chwyt(karta["key"], case["id"]))
        znalezione = set()
        for plik in recenzja:
            _szesnastki(json.loads(plik.read_text(encoding="utf-8")), znalezione)
        assert znalezione, (partia, "brak uchwytów — test nic nie sprawdza")
        obce = znalezione - osiagalne
        assert obce == set(), (partia, sorted(obce)[:3])
        # 175 przypadków w partiach 25 i 25b; liczba z nagrania, nie z fantazji.
        assert len(znalezione) == 175, (partia, len(znalezione))


def test_narzedzie_czyta_oba_ksztalty_slepej_recenzji():
    """Regresja: `verdicts` (partia 25b) zamiast `cards` znikało bez ostrzeżenia.

    Skutek nie był kosmetyczny: kandydaci recenzowani tylko w 25b dostawali
    `brak_slepej_recenzji`, a `recenzja_otwarta` traciła werdykt recenzenta.
    """
    from tools.rdzen_lista import _piloci

    pil = _piloci()
    for partia in PILOTE:
        for plik in sorted(AUDYTY.glob(f"{partia}-slepa-recenzja*.json")):
            dane = json.loads(plik.read_text(encoding="utf-8"))
            po_kluczu = {}
            if "cards" in dane:
                po_kluczu = {k["key"]: k for k in dane["cards"]}
            else:
                po_kluczu = dane["verdicts"]
            assert po_kluczu, (plik.name, sorted(dane)[:4])
            for klucz, werdykty in po_kluczu.items():
                wpis = pil.get(klucz)
                assert wpis is not None, (plik.name, klucz)
                assert wpis.get("recenzja") is True, (plik.name, klucz)
                oczekiwane = set()
                for werdykt in ("full", "reject", "uncertain"):
                    oczekiwane |= set(werdykty.get(werdykt, []))
                widoczne = {ch for ch, w in (wpis.get("slepe") or {}).items()}
                assert oczekiwane <= widoczne, (plik.name, klucz,
                                                sorted(oczekiwane - widoczne)[:3])


def test_zamrozony_artefakt_pokazuje_otwarte_decyzje_a_nie_historie():
    """Liczniki zmierzone na trzech partiach: 20 decyzji, w tym 12 na wzorcu."""
    lista = json.loads(SCIEZKA_LISTY.read_text(encoding="utf-8"))
    licznik = podsumowanie(lista)
    assert licznik["decyzje_otwarte"] == 20, licznik
    assert licznik["kandydaci_z_decyzja"] == 16, licznik
    otwarte = [o for w in lista["kandydaci"] for o in w.get("recenzja_otwarta", [])]
    assert sum(1 for o in otwarte if o["przypadek"] == "reference") == 12
    # Cała dwudziestka ma dziś `zgodne: True`. Gdyby blokada miała zależeć od
    # biegu, zniknęłaby cala dwudziestka — to jest dowód, że nie może.
    assert all(o["zgodne"] is True for o in otwarte)
    for wpis in lista["kandydaci"]:
        for rozj in wpis.get("rozjezd_nagrania", []):
            assert rozj.split(":")[-1] not in DECYZJE, (wpis["klucz"], rozj)


def test_kolejka_decyzji_pokazuje_obie_strony_sporu():
    """Bez materialu „podejm 20 decyzji” jest poleceniem nie do wykonania."""
    from tools.rdzen_lista import kolejka_decyzji, renderuj_kolejke

    lista = json.loads(SCIEZKA_LISTY.read_text(encoding="utf-8"))
    pozycje = kolejka_decyzji(lista)
    assert len(pozycje) == 20, len(pozycje)
    wymagane = {"klucz", "przypadek", "status", "slepy_recenzent",
                "oczekiwane_z_karty", "wzorzec_sha256", "prompt_efektywny_sha256"}
    assert all(wymagane <= set(p) for p in pozycje)
    markdown = renderuj_kolejke(pozycje)
    assert markdown.count("\n## ") == 16, markdown.count("\n## ")
    assert "Pozycji: 20 w 16 kandydatach" in markdown


def test_osiem_kandydatow_nie_uda_juz_gotowych_do_recenzji():
    """Recesja tej poprawki: poniżsi mieli `blokada: []` przy otwartej decyzji."""
    lista = json.loads(SCIEZKA_LISTY.read_text(encoding="utf-8"))
    gotowi = {w["klucz"] for w in lista["kandydaci"] if not w.get("blokada")}
    for klucz in ("instr-h-zakaz-cyfr", "json-v-schema-warunkowy", "kod-parser-csv",
                  "logika-blad-wnioskowania", "mat-procent-odwrotny",
                  "mat-wyznacznik-3x3", "prob-bayes-test",
                  "wniosk-h-konieczny-czy-wystarczajacy"):
        assert klucz not in gotowi, klucz


@pytest.fixture(scope="module")
def material():
    """Jeden przeliczony materiał na moduł — `--material` woła oceniaczy 20 razy."""
    from tools.rdzen_lista import material_recenzji

    lista = json.loads(SCIEZKA_LISTY.read_text(encoding="utf-8"))
    return material_recenzji(lista)


def test_material_recenzji_daje_tekst_ktorego_artefakt_nie_nosi(material):
    """Bez treści odpowiedzi „podejm 20 decyzji" jest poleceniem o etykiecie statusu.

    Artefakt celowo nie nosi `odpowiedz` (74 kandydatów to 178 kB), więc materiał
    musi brać treść z karty i z dzisiejszego ewaluatora, a nie z manifestu.
    """
    from tools.rdzen_lista import kolejka_decyzji

    lista = json.loads(SCIEZKA_LISTY.read_text(encoding="utf-8"))
    assert [(p["klucz"], p["przypadek"]) for p in material] == \
           [(p["klucz"], p["przypadek"]) for p in kolejka_decyzji(lista)]
    assert len(material) == 20, len(material)
    for p in material:
        assert not p.get("blad"), p
        assert len(p["polecenie"]) > 20, p["klucz"]
        assert p["odpowiedz"], p["klucz"]
        assert p["detail"], p["klucz"]
        assert p["zrodlo_tekstu"] in {"reference_solution(task)",
                                      "karta (zamrożona odpowiedź)"}, p["klucz"]


def test_material_liczony_na_zywo_zgadza_sie_z_zamrozonym_artefaktem(material):
    """Rozjazd żywego pomiaru z artefaktem znaczy, że drzewo uciekło od `--wpisz`.

    Materiał nie jest artefaktem i nie może być — pokazuje DZIŚ. Jeśli więc liczby
    przestaną się zgadzać, to materiał kłamie albo manifest jest nieświeży; oba
    przypadki muszą czerwienieć, a nie być „do sprawdzenia ręcznie".
    """
    for p in material:
        assert abs(float(p["score_zywo"]) - float(p["score_dzis"])) < 1e-9, p["klucz"]
    # Census z nagrań: 12 stanowisk autora (8 `full` + 4 `pending`), 6 notek
    # recenzenta, 8 pozycji bez żadnego wpisu. To dowód, że dane autora realnie
    # docierają do materiału, a nie tylko pole istnieje.
    assert sum(1 for p in material if p["decyzja_autora"]) == 12
    assert sum(1 for p in material if p["decyzja_autora"] == "pending") == 4
    assert sum(1 for p in material if p["notka_recenzenta"]) == 6


def test_plotno_nie_pozwala_tresci_przebic_ogrodzenia():
    """Ogrodzenie musi być dłuższe niż cokolwiek w środku — lekcja `test_0607`.

    Odpowiedzi bywają kodem python z własnymi ```; blok, który otwiera się treścią,
    jest gorszy niż brak bloku, bo recenzent czyta ucięty materiał.
    """
    import re

    from tools.rdzen_lista import _plotno

    for tresc in ("prosty tekst",
                  "kod:\n```python\nx = 1\n```\nkoniec",
                  "podwójne: ````a```` i piętrowe `````b`````"):
        blok = _plotno(tresc)
        linie = blok.splitlines()
        ogrodzenie = linie[0]
        assert len(ogrodzenie) >= 3
        assert linie[-1] == ogrodzenie, tresc
        assert all(not l.startswith(ogrodzenie) for l in linie[1:-1]), tresc
        najd = max((len(m) for m in re.findall(r"`+", tresc)), default=0)
        assert len(ogrodzenie) > najd, (tresc, ogrodzenie)


def test_material_rendruje_pochodzenie_i_nie_wystawia_werdyktu(material):
    """Sam materiał jest bezstronny; ostrzeżenie o pochodzeniu jest w nim obowiązkowe."""
    from tools.rdzen_lista import renderuj_material

    lista = json.loads(SCIEZKA_LISTY.read_text(encoding="utf-8"))
    markdown = renderuj_material(material, lista)
    assert "Ostrzeżenie o pochodzeniu" in markdown
    assert sum(1 for l in markdown.splitlines()
               if l.startswith("### Uzasadnienie oceny")) == 20
    assert sum(1 for l in markdown.splitlines()
               if l.startswith("### Przedmiot sporu")) == 20
    assert markdown.count("Stanowisko autora stanu: `brak wpisu`") == 8
    assert "ROZJAZD z artefaktem" not in markdown
    # Samoocena nie jest recenzentem (pkt 3) — narzędzie nie ma prawa wystawiać
    # rekomendacji, nawet „z oczywistych względów".
    assert "rekomendacj" not in markdown.lower()


ZMIENIONE_POLECENIE = ["instr-h-zakaz-cyfr", "json-v-schema-warunkowy",
                       "kod-liczby-rzymskie", "kod-parser-csv", "log-negacja-zlozona",
                       "mat-rownanie", "sqlite-podstawy", "stat-mediana",
                       "u-top-zera-silnia", "wniosk-h-kwantyfikatory-i-zaprzeczenie"]


def test_dowody_z_pilotaazu_pod_innym_poleceniem_sa_ostrzezeniem():
    """Artefakt musi mówić, pod jakim tekstem powstał dowód, nie tylko jaki jest dziś.

    Pinuje się `prompt_efektywny_sha256` (dzisiejszy), więc po edycji polecenia
    wpis wyglądałby na zdrowy, a cała jego dowodowa historia (ślepy werdykt,
    rozstrzygnięcie) dotyczyłaby tamtego brzmienia. Zmierzone 2026-12-11: 10 z 74
    kandydatów, żaden z nich nie jest `gotowy_do_recenzji`, więc zmiana tekstu NIE
    może być blokadą — dziś byłaby nią dla zera przypadków, a czy miałaby być nią
    kiedyś, rozstrzyga człowiek, nie narzędzie w ciszy.
    """
    lista = json.loads(SCIEZKA_LISTY.read_text(encoding="utf-8"))
    flaga = sorted(w["klucz"] for w in lista["kandydaci"]
                   if w.get("prompt_z_karty_sha256")
                   and w["prompt_z_karty_sha256"] != w.get("prompt_efektywny_sha256"))
    assert flaga == sorted(ZMIENIONE_POLECENIE), flaga
    assert podsumowanie(lista)["z_inna_karta_promptu"] == 10
    bledy, ostrzezenia = sprawdz(lista)
    assert bledy == [], bledy
    assert sorted(o.split(":")[0] for o in ostrzezenia if "innym poleceniem" in o) \
        == sorted(ZMIENIONE_POLECENIE), ostrzezenia
    gotowi = {w["klucz"] for w in lista["kandydaci"] if not w.get("blokada")}
    assert not (gotowi & set(flaga)), gotowi & set(flaga)


def test_luka_procesu_nie_wspomina_o_zmianie_polecenia():
    """Tam leży prawdziwe ryzyko: pięciu kandydatów blokuje TYLKO luka procesu.

    Oni nie mają otwartej decyzji, więc recenzent dopinający `brak_slepej_recenzji`
    może przenieść werdykt wystawiony pod tamtym brzmieniem i artefakt ogłosi go
    gotowym. Test nie tego zabrania — on pilnuje, żeby to nie zniknęło z widoku
    razem z ostrzeżeniem.
    """
    lista = json.loads(SCIEZKA_LISTY.read_text(encoding="utf-8"))
    wpisy = {w["klucz"]: w for w in lista["kandydaci"]}
    tylko_luka = [k for k in ZMIENIONE_POLECENIE
                  if set(wpisy[k].get("blokada", []))
                  == {"brak_rozstrzygniecia", "brak_slepej_recenzji"}]
    assert len(tylko_luka) == 5, tylko_luka
    for klucz in tylko_luka:
        assert not any("poleceniem" in b for b in wpisy[klucz]["blokada"]), klucz


def test_material_oznacza_werdykty_wystawione_pod_innym_tekstem(material):
    """Ślepy `reject` o tamtym brzmieniu nie jest zdaniem o tym zadaniu."""
    from tools.rdzen_lista import renderuj_material

    lista = json.loads(SCIEZKA_LISTY.read_text(encoding="utf-8"))
    inna = sorted(f"{p['klucz']}/{p['przypadek']}" for p in material
                  if p["polecenie_z_karty"] == "INNE")
    assert inna == ["instr-h-zakaz-cyfr/reference", "json-v-schema-warunkowy/reference",
                    "kod-liczby-rzymskie/wrong_four",
                    "kod-parser-csv/quote_aware_split", "kod-parser-csv/reference",
                    "sqlite-podstawy/swapped_columns"], inna
    assert sum(1 for p in material if p["polecenie_z_karty"] == "identyczne") == 14
    markdown = renderuj_material(material, lista)
    assert "**Polecenie a tekst, pod którym powstał werdykt:** 6 z 20" in markdown
