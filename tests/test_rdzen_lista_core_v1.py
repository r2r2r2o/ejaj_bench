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
from tools.rdzen_lista import (SCHEMA, SCIEZKA_LISTY, compute_set_label, podsumowanie,
                               sprawdz)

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
