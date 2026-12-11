#!/usr/bin/env python3
"""Członkostwo rdzenia `core-v1` — artefakt i walidacja kontraktu.

Realizuje pkt 1 kontraktu z `docs/walidacja-rdzenia.md` („Proponowany kontrakt
(niezaimplementowany)”): `core-v1` ma być JAWNĄ, wersjonowaną listą kluczy, gdzie
każdy wpis nosi odciski efektywnego promptu, wzorca i rubryki wraz z zależnościami
i numerem polityki oceny; lista nie może mieć duplikatów, a `experimental` jest jej
dopełnieniem raportowanym osobno.

Dlaczego to osobne narzędzie, a nie filtr w `runner`: członkostwo rdzenia jest
decyzją merytoryczną pod nadzorem, a nie wynikiem przeliczenia rejestru. Narzędzie
nie wymyśla więc odcisków — bierze je z tych samych źródeł, które liczą manifest i
wysyłają prompt, żeby lista nie mogła rozjechać się z kodem:

* odcisk efektywnego promptu → `localbench.tasks.build_user_prompt` (to, co widzi
  model, w tym dyrektywa językowa — patrz WADA #74 w `tasks_version`),
* odcisk wzorca → `localbench.v3.reference.reference_solution` (właściciel reguły
  ogrodzeń, A25),
* odciski CONTENT/RUBRIC → `localbench.tasks_version.sygnatura_zadania`,
* numer polityki oceny → `localbench.runspec.GRADER_VERSION`.

Kandydatury wywodzone są z przebiegów pilotażu (karty + rozstrzygnięcia + ślepa
recenzja), NIE z heurystyki po rejestrze. Dopuszczenie (`admitowani`) wymaga
recenzji niezależnej zgodnie z pkt 3 planu — ta lista tego nie stwierdza, więc
`admitowani` pozostaje pusty, a `status` to `kandydaci`. Walidator pilnuje, żeby
`zamrozona` nie mogła być ogłoszona przy pustej liście.

Statusy z nagrań rozstrzygnięć są rozłączane na trzy rodziny, bo nie są tym samym:
`confirmed_met` domyka wpis, `false_pass` / `false_reject` / `undercredited_pass`
twierdzą coś o gradrze i tylko te rozstrzyga pomiar na tym drzewie, a
`needs_adjudication` / `needs_contract_decision` / `card_review_disagreement` /
`ambiguous_contract` są stanem decyzji — pomiar ich nie obala (gradr daje 1,000
właśnie dlatego, że rubryka jest tak napisana, jak ją kwestionuje recenzent), więc
blokują etykietą `decyzja:` i są pokazane recenzentowi w `recenzja_otwarta`.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import sys
from functools import lru_cache

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from localbench.runspec import GRADER_VERSION            # noqa: E402
from localbench.tasks import build_user_prompt, get_tasks  # noqa: E402
from localbench.tasks_version import sygnatura_zadania   # noqa: E402
from localbench.v3.reference import reference_solution   # noqa: E402

REPO = pathlib.Path(__file__).resolve().parents[1]
SCIEZKA_LISTY = REPO / "manifest" / "core-v1.json"
PILOTE = ("pilot-rdzenia-24", "pilot-rdzenia-25", "pilot-rdzenia-25b")
AUDYTY = REPO / "JSONdata" / "audit_data"
SCHEMA = "localbench-core-membership-v1"
# Statusy rozstrzygnięcia, które NIE blokują kandydatury. `confirmed_met` = zgoda
# recenzenta z replayem; wszystko inne (m.in. `false_reject`, `mismatch`) znaczy,
# że rubryka nadal myli się na zamrożonej odpowiedzi.
DOMKNIETE = frozenset({"confirmed_met"})

# Statusy spoza `DOMKNIETE` to nie jest jedna rodzina. Myliłem je ze sobą i artefakt
# kłamał: wszystkie 20 stanów decyzji lądowało w `rozjezd_nagrania` jako „historia”,
# a 8 kandydatów miało `blokada: []`, czyli było liczonych do `gotowi_do_recenzji`.
#
# `OBRALNE_Z_POMIARU` — status twierdzi coś o gradrze na zamrożonej odpowiedzi, więc
# rozstrzyga go bieg: dzisiejszy wyrok zgodny z oczekiwaniem znaczy, że nagranie
# opisywało dawne drzewo. Zmierzone: wszystkie 34 `false_pass`, 25 `false_reject` i
# 11 `undercredited_pass` są na obecnym drzewie zgodne z oczekiwaniem.
#
# `DECYZJE` — status nie twierdzi NIC o gradrze. Mówi, że decyzja recenzenta nie
# zapadła albo że recenzent i karta nie zgadzają się co do kontraktu. Pomiar go nie
# obali i nie wolno go zdejmować biegiem: gradr wystawia 1,000 właśnie dlatego, że
# rubryka jest napisana tak, jak ją kwestionuje recenzent. Zmierzone: wszystkich 20
# takich statusów ma dziś `zgodne: True`, a 12 z 20 dotyczy samego wzorca
# (`reference`) — więc zielony pomiar przy nich dowodziłby tylko, że nikt nie spojrzał.
OBRALNE_Z_POMIARU = frozenset({"false_pass", "false_reject", "undercredited_pass"})
DECYZJE = frozenset({"needs_adjudication", "needs_contract_decision",
                     "card_review_disagreement", "ambiguous_contract"})


def _h(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _wejdz(node, szukany: str, wypl: list) -> None:
    """Znajdz dicty z danym kluczem bez znajomości głębokości pliku."""
    if isinstance(node, dict):
        if szukany in node:
            wypl.append(node)
        for wart in node.values():
            _wejdz(wart, szukany, wypl)
    elif isinstance(node, list):
        for wart in node:
            _wejdz(wart, szukany, wypl)


def _werdykty_slepe(dane: dict) -> dict[str, dict]:
    """Werdyty ślepego recenzenta pogrupowane po kluczu zadania.

    Nagrania mają DWA kształty, oba prawdziwe i żaden nie jest błędem:
    `pilot-rdzenia-25-slepa-recenzja.json` to `{"cards": [{"key", "full",
    "reject", "uncertain", "notes"}]}`, a `pilot-rdzenia-25b-…json` to
    `{"schema", "source", "inputs", "verdicts": {key: {full, reject,
    uncertain}}}`. Czytanie wyłącznie `cards` (tak było) cicho pomijało całą
    partię 25b — 175 werdyktów recenzenta znikało, a kandydaci z tej partii
    dostawali `brak_slepej_recenzji`. Kształt nieznany zatrzymuje narzędzie.
    """
    if "cards" in dane:
        wyj = {}
        for karta in dane["cards"]:
            klucz = karta.get("key")
            if klucz:
                wyj[klucz] = karta
        return wyj
    if "verdicts" in dane and isinstance(dane["verdicts"], dict):
        return {k: v for k, v in dane["verdicts"].items() if isinstance(v, dict)}
    raise SystemExit(
        "nieznany kształt ślepej recenzji: "
        f"{sorted(dane)[:6]} — wymagane `cards` albo `verdicts`")


def _piloci() -> dict[str, dict]:
    """Per-klucz: w jakich pilotażach brał udział i czym się skończyło."""
    st: dict[str, dict] = {}
    for partia in PILOTE:
        karty = AUDYTY / f"{partia}-karty.json"
        if not karty.exists():
            continue
        for karta in json.loads(karty.read_text(encoding="utf-8")).get("cards", []):
            klucz = karta.get("key")
            if klucz:
                st.setdefault(klucz, {"pilote": set()})["pilote"].add(partia)

        roz = []
        for plik in sorted(AUDYTY.glob(f"{partia}-rozstrzygniecia*.json")):
            _wejdz(json.loads(plik.read_text(encoding="utf-8")), "status", roz)
        for e in roz:
            klucz = e.get("key")
            if klucz:
                st.setdefault(klucz, {"pilote": set()}).setdefault("statusy", []).append(
                    (e.get("id"), e.get("status")))

        for plik in sorted(AUDYTY.glob(f"{partia}-slepa-recenzja*.json")):
            for klucz, werdykty in _werdykty_slepe(
                    json.loads(plik.read_text(encoding="utf-8"))).items():
                wpis = st.setdefault(klucz, {"pilote": set()})
                wpis["recenzja"] = True
                for werdykt in ("full", "reject", "uncertain"):
                    for chwyt in werdykty.get(werdykt, []):
                        wpis.setdefault("slepe", {})[chwyt] = werdykt
    return st


def _chwyt(klucz: str, przypadek: str) -> str:
    """Uchwyt przypadku w ślepej recenzji — receptura generatora kart, nie moja.

    `tools/audyt_pilot_rdzenia.py:104` numeruje odpowiedzi `sha256(f"{key}:{id}")[:16]`
    i sortuje je, żeby kolejność nie zdradzała oczekiwanej oceny. Odcisk odpowiedzi
    (`odpowiedz_sha256`, też 16 hex) to INNA przestrzeń i nie da się nim zbiegać
    warstw — zmierzone: 175/175 pudel, zanim to przeczytałem.
    """
    return hashlib.sha256(f"{klucz}:{przypadek}".encode("utf-8")).hexdigest()[:16]


# ── pomiar: blokada musi być potwierdzona na obecnym drzewie ──────────────────
#
# Zmierzone: 34 przypadki oznaczone w nagraniach `false_pass` i 25 oznaczonych
# `false_reject` dają na obecnym drzewie wyrok zgodny z oczekiwaniem (0 nadal
# złych). Blokada liczona z samego `status` z nagrania ogłaszałaby więc dug
# gradra, którego nie ma — i taki artefakt zacommitowałem. Nagranie opisuje
# drzewo z czasu pilotażu, nie kodeks; jest pochodnym, nie dowodem.
OCZEKIWANIA = frozenset({"below_pass", "pass", "full"})
# Przypadek `reference` NIE może być mierzony tekstem z karty: karta trzyma w nim
# prozę recenzenta, a nie zamrożony wzorzec zadania. Zmierzone na 7 kluczach — teks
# z karty dawał 0,000, a `reference_solution(task)` dla tego samego zadania 1,000
# (`prob-urny-bayes`: „P = 1/3 …" vs „P(A|czerwona) = 1/3 …"). Te wpisy są więc
# rozwiązywane z źródła właściwego dla pytania, które zadają: czy wzorzec przechodzi
# własny grader. Poprzeczką jest `pass`, nie `full` — wymaganie pełnego punktu
# zamieniałoby surowość rubryki w „defekt wzorca", a to jest właśnie wyrok, który
# należy do recenzenta.
PRZYPADKI_Z_ZADANIA = frozenset({"reference"})


def _osiagniete(expected: str, score: float) -> bool:
    from localbench.scoring import PASS_THRESHOLD

    if expected == "below_pass":
        return score < PASS_THRESHOLD
    if expected == "pass":
        return score >= PASS_THRESHOLD
    return score >= 0.999


def _przypadki() -> dict[str, list[dict]]:
    """Zamrożone odpowiedzi z kart: {klucz: [{id, oczekiwane, odpowiedz}]}.

    `odpowiedz: None` znaczy „do wypełnienia z właściwego źródła" — tak traktuje
    się przypadek `reference`. Karta ma w nim prozę recenzenta (zmierzone: 0,000
    na gradrze, który wystawia 1,000 wzorcowi z `reference_solution`), więc teks z
    karty nie może być przedmiotem pomiaru; zamiast go porzucać, pytamy o to, o co
    ten przypadek naprawdę pyta: czy zamrożony wzorzec przechodzi własny grader.
    """
    st: dict[str, list[dict]] = {}
    for partia in PILOTE:
        plik = AUDYTY / f"{partia}-karty.json"
        if not plik.exists():
            continue
        for karta in json.loads(plik.read_text(encoding="utf-8")).get("cards", []):
            klucz = karta.get("key")
            if not klucz:
                continue
            for case in karta.get("cases", []):
                if not case.get("answer"):
                    continue
                if case.get("id") in PRZYPADKI_Z_ZADANIA:
                    st.setdefault(klucz, []).append({
                        "id": case.get("id"),
                        "oczekiwane": "pass",
                        "odpowiedz": None,
                        "zrodlo": "reference_solution(task)",
                    })
                    continue
                st.setdefault(klucz, []).append({
                    "id": case.get("id"),
                    "oczekiwane": case.get("expected") or "",
                    "odpowiedz": case["answer"],
                })
    return st


@lru_cache(maxsize=1)
def _prompty_z_kart() -> dict[str, str]:
    """Polecenie zamrożone w karcie pilotażu: `{klucz: odcisk pełny}`.

    Artefakt pinuje DZISIEJSZY odcisk promptu, więc po zmianie polecenia nie da się
    z niego odczytać, pod jakim tekstem powstały dowody (werdykt ślepy,
    rozstrzygnięcie). Zmierzone na bieżącym drzewie: dotyczy to 10 z 74 kandydatów
    i 6 z 20 otwartych decyzji. Bez tego pinu `sprawdz` nie mógłby ostrzec, że
    recenzent dopinający brakującą recenzję dostaje werdykt o innym zadaniu niż to,
    które wchodzi na listę.
    """
    prompty: dict[str, str] = {}
    for partia in PILOTE:
        plik = AUDYTY / f"{partia}-karty.json"
        if not plik.exists():
            continue
        for karta in json.loads(plik.read_text(encoding="utf-8")).get("cards", []):
            klucz, prompt = karta.get("key"), karta.get("prompt")
            if not klucz or prompt is None:
                continue
            if klucz in prompty and prompty[klucz] != _h(prompt):
                raise SystemExit(f"{klucz}: dwie karty z różnym poleceniem — "
                                 "nie ma czego spinać, rozstrzygnij to ręcznie")
            prompty[klucz] = _h(prompt)
    return prompty


def _rozwiaz_przypadek(przyp: dict, zad) -> str | None:
    """Teks dla oceniacza, zawsze z źródła właściwego dla danego przypadku."""
    if przyp.get("odpowiedz") is not None:
        return przyp["odpowiedz"]
    if przyp.get("zrodlo") == "reference_solution(task)":
        return reference_solution(zad) or None
    return None


def _pomiar(klucz: str, zad) -> list[dict]:
    """Wyrok obecnego gradra na zamrożonych odpowiedziach tego zadania.

    Zwraca pusto dla zadania bez mierzalnych przypadków — to NIE jest „brak
    błędu", tylko „brak podstawy do blokady", więc woła o revię, nie zielone
    światło; rozróżnia to `brak_mierzalnego_przypadku` w blokadach.
    """
    from localbench.quality import _evaluate

    wyniki = []
    for przyp in _przypadki().get(klucz, []):
        if przyp["oczekiwane"] not in OCZEKIWANIA:
            continue
        tekst = _rozwiaz_przypadek(przyp, zad)
        # Składnia wpisu: `odpowiedz` jest w artefakcie zbędna (to pełne teksty
        # odpowiedzi — 74 kandydatów robiło z tego 178 kB), a jej odcisk wiąże
        # wyrok z konkretnym tekstem bez przenoszenia treści do manifestu.
        meta = {k: v for k, v in przyp.items() if k != "odpowiedz"}
        meta["odpowiedz_sha256"] = _h(tekst)[:16] if tekst else None
        if not tekst:
            meta["blad"] = "brak_tekstu_do_oceny"
            wyniki.append(meta)
            continue
        try:
            score = float(_evaluate(zad, tekst)[0])
        except Exception as exc:                            # noqa: BLE001
            meta["blad"] = type(exc).__name__
            wyniki.append(meta)
            continue
        meta["score"] = round(score, 6)
        meta["zgodne"] = _osiagniete(przyp["oczekiwane"], score)
        wyniki.append(meta)
    return wyniki


def _zaleznosci(zad) -> dict:
    """Zależności odtwarzalne z DEKLARACJI zadania, nie ze środowiska.

    Środowisko (czy jest `kotlinc`) zmienia wynik, ale nie może zmieniać
    zamrożonej listy — inaczej ta sama lista dawałaby inny odcisk na każdej
    maszynie i `--check` w CI byłby loterią.
    """
    return {
        "wykonanie": bool(getattr(zad.evaluator, "requires_exec", False)),
        "rodzaj": zad.kind or "",
        "pliki_fixture": sorted((getattr(zad, "data_files", None) or {}).keys()),
    }


def zbuduj_liste(set_label: str, *, mierzyc: bool = True) -> dict:
    from localbench.scoring import PASS_THRESHOLD

    rejestry = {zad.key: zad for zad in get_tasks()}
    pil = _piloci()
    prompty = _prompty_z_kart()
    kandydaci = []
    for klucz in sorted(pil):
        zad = rejestry.get(klucz)
        if zad is None:
            # Klucz z pilotażu wypadł z rejestru — to nie kandydatura, tylko
            # rozjazd artefaktów; zostawiamy go, żeby `--check` go pokazał.
            kandydaci.append({"klucz": klucz, "pilote": sorted(pil[klucz]["pilote"]),
                              "w_rejestrze": False, "blokada": ["klucz_nie_w_rejestrze"]})
            continue
        statusy = pil[klucz].get("statusy") or []
        mierz = _pomiar(klucz, zad) if mierzyc else []
        # Przypadek mierzony i niezgodny z oczekiwaniem = prawdziwy dug.
        zle = {w["id"]: w for w in mierz if w.get("blad") or not w.get("zgodne")}
        zmierzone = {w["id"] for w in mierz}
        znane_id = {cid for cid, _st in statusy}
        blokady: list[str] = []
        z_nagrania: list[str] = []
        otwarte_map: dict[tuple[str, str], dict] = {}
        for cid, st in statusy:
            if st in DOMKNIETE:
                continue
            # Stan decyzji NIE przechodzi przez pomiar (patrz komentarz przy
            # `DECYZJE`): „zgodne: True” znaczy tu tylko, że gradr jest zgodny z
            # kartą, a to właśnie jest pod recenzją. Etykieta `decyzja:` nie może
            # więc trafić do `rozjezd_nagrania` i `sprawdz` jej nie obala.
            if st in DECYZJE:
                blokady.append(f"decyzja:{cid}:{st}")
                # Kluczem jest (przypadek, status), bo to samo rozstrzygniecie bywa
                # zapisane w kilku plikach partii — mapa, nie lista, zeby licznik
                # `decyzje_otwarte` nie zależał od tego, ile razy coś przepisano.
                otwarte_map[(cid, st)] = {
                    "przypadek": cid,
                    "status": st,
                    "slepy": (pil[klucz].get("slepe") or {}).get(_chwyt(klucz, cid)),
                    "oczekiwane": next((w.get("oczekiwane") for w in mierz
                                        if w.get("id") == cid), None),
                    "score": next((w.get("score") for w in mierz
                                   if w.get("id") == cid), None),
                    "zgodne": next((w.get("zgodne") for w in mierz
                                    if w.get("id") == cid), None),
                }
                continue
            if st not in OBRALNE_Z_POMIARU:
                # Status spoza trzech znanych rodzin nie wolno przepuscic cicho —
                # tak samo, jak nie przechodzi nieznany `kind` w `test_0607`.
                blokady.append(f"rozstrzygniecie-nieznany:{st}")
                continue
            # Trzy stany, nie dwa. Tylko „zmierzone i zgodne” zwalnia blokadę;
            # „nie zmierzone” (np. `reference`, gdzie karta trzyma prozę
            # recenzenta) NIE może znaczyć „zdrowy” — to brak podstawy, nie dowód.
            # Identyfikator przypadku jest w etykiecie, bo bez niego `sprawdz` nie
            # odróżni blokady uzasadnionej od bloady podanej w próżnię (zmierzone).
            if not mierzyc:
                blokady.append(f"rozstrzygniecie:{st}")
            elif cid in zle:
                blokady.append(f"rozstrzygniecie:{cid}:{st}")
            elif cid in zmierzone:
                # Nagranie mówiło „źle”, dzisiejszy gradr jest zgodny z
                # oczekiwaniem. To informacja o historii, nie podstawa blokady.
                z_nagrania.append(f"rozstrzygniecie:{cid}:{st}")
            else:
                blokady.append(f"rozstrzygniecie:{cid}:{st}:niezmierzone")
        # Rozjazd zmierzony teraz, którego nagranie w ogóle nie widziało.
        for cid, w in sorted(zle.items()):
            if cid not in znane_id:
                powod = w.get("blad") or f"{w.get('oczekiwane')}!={w.get('score')}"
                blokady.append(f"pomiar:{cid}:{powod}")
        if mierzyc and not mierz:
            # Brak żadnego mierzalnego przypadku nie jest dowodem zdrowego gradra.
            blokady.append("brak_mierzalnego_przypadku")
        if not statusy:
            blokady.append("brak_rozstrzygniecia")
        if not pil[klucz].get("recenzja"):
            blokady.append("brak_slepej_recenzji")
        sygn = sygnatura_zadania(zad, zad.evaluator)
        kandydaci.append({
            "klucz": klucz,
            "w_rejestrze": True,
            "pilote": sorted(pil[klucz]["pilote"]),
            "rewizja": 1,
            "prompt_efektywny_sha256": _h(build_user_prompt(zad)),
            # Osobny pin dla tekstu, pod ktorym powstaly DOWODY. Bez tego artefakt
            # po zmianie polecenia pokazuje „zgoda z kartą”, a ta zgoda dotyczy
            # innego zdania niż to, które jest na liście.
            "prompt_z_karty_sha256": prompty.get(klucz),
            "wzorzec_sha256": _h(reference_solution(zad) or ""),
            "content_sha256": sygn["content"],
            "rubric_sha256": sygn["rubric"],
            "polityka_oceny": GRADER_VERSION,
            "zaleznosci": _zaleznosci(zad),
            "blokada": sorted(set(blokady)),
            "rozjezd_nagrania": sorted(set(z_nagrania)),
            # Druga strona tej samej monety: `blokada` mówi, że coś nie domknięte, a
            # to pole pokazuje recenzentowi, CZEGO dotyczy i co na dany temat mówią
            # obie warstwy — werdykt ślepej recenzji oraz dzisiezy pomiar.
            "recenzja_otwarta": [otwarte_map[k] for k in sorted(otwarte_map)],
            "pomiar_przypadki": mierz,
        })
    return {
        "schema": SCHEMA,
        "etykieta_rdzenia": "core-v1",
        # `kandydaci` = lista istnieje i jest sprawdzalna, ale nikt nie ma
        # udokumentowanej recenzji niezależnej. `zamrozona` wymaga nie pustej
        # `admitowani` i jest pilnowana w `sprawdz`.
        "status": "kandydaci",
        "rejestr_set_label": set_label,
        "polityka_oceny": GRADER_VERSION,
        "pomiar": {
            "wykonany": mierzyc,
            "prag": PASS_THRESHOLD,
            "reference_przez_zrodlo": sorted(PRZYPADKI_Z_ZADANIA),
            "wyjasnienie": "blokada wymaga rozjazdu zmierzonego na tym drzewie; "
                           "status z nagrania jest tylko pochodnym",
        },
        "admitowani": [],
        "kandydaci": kandydaci,
    }


def sprawdz(lista: dict) -> tuple[list[str], list[str]]:
    """(błędy, ostrzeżenia). Pusta lista błędów oznacza, że lista jest zgodna.

    Ostrzeżeniem jest tylko to, co jest oczekiwane między bumpami (inna wersja
    rejestru niż w zamrożonym wpisie) — błędem jest rozjazd, którego nie da się
    wyjaśnić decyzją: duplikat, admitowany bez wpisu, `zamrozona` przy pustej
    liście, klucz poza rejestrem albo odcisk inny niż wyliczony z rejestru.
    """
    bledy: list[str] = []
    ostrzezenia: list[str] = []
    if lista.get("schema") != SCHEMA:
        bledy.append(f"schema: oczekiwano {SCHEMA!r}")
    if lista.get("status") not in {"kandydaci", "zamrozona"}:
        bledy.append(f"status nieznany: {lista.get('status')!r}")

    admitowani = [w["klucz"] for w in lista.get("admitowani", [])]
    if lista.get("status") == "zamrozona" and not admitowani:
        bledy.append("status `zamrozona` przy pustej liście admitowanych")

    # Pkt 3 planu dopuszczenia: zapis przyjęcia wiąże identyfikację autora i
    # recenzenta, wersje, decyzję oraz dowody; recenzentem nie może być autor
    # zadania ani autor naprawy. Bez tego wpis jest deklaracją, nie przyjęciem —
    # dlatego `admitowani` nie może urosnąć „przy okazji” zielonego replaya.
    for wpis in lista.get("admitowani", []):
        powiazanie = wpis.get("przywiazanie") or {}
        braki = [pole for pole in ("autor", "recenzent", "wersja_recenzji",
                                   "decyzja", "dowody")
                 if not powiazanie.get(pole)]
        if braki:
            bledy.append(f"{wpis['klucz']}: przyjęcie bez {braki}")
        elif powiazanie["autor"] == powiazanie["recenzent"]:
            bledy.append(f"{wpis['klucz']}: autor przyjęcia jest jednocześnie recenzentem")

    klucze = [w["klucz"] for w in lista.get("kandydaci", [])]
    duplikaty = sorted({k for k in klucze if klucze.count(k) > 1})
    if duplikaty:
        bledy.append(f"duplikaty kandydatów: {duplikaty}")
    wtopione = sorted(set(admitowani) - set(klucze))
    if wtopione:
        bledy.append(f"admitowani bez wpisu kandydata: {wtopione}")

    rejestry = {zad.key: zad for zad in get_tasks()}
    biezacy_set = compute_set_label()
    for wpis in lista.get("kandydaci", []):
        klucz = wpis["klucz"]
        zad = rejestry.get(klucz)
        if zad is None:
            bledy.append(f"{klucz}: w liście, brak w rejestrze")
            continue
        if wpis.get("w_rejestrze") is False:
            bledy.append(f"{klucz}: oznaczony poza rejestrem, a istnieje")
        sygn = sygnatura_zadania(zad, zad.evaluator)
        oczekiwane = {
            "prompt_efektywny_sha256": _h(build_user_prompt(zad)),
            "wzorzec_sha256": _h(reference_solution(zad) or ""),
            "content_sha256": sygn["content"],
            "rubric_sha256": sygn["rubric"],
            "polityka_oceny": GRADER_VERSION,
        }
        for pole, wart in oczekiwane.items():
            if wpis.get(pole) not in (None, wart):
                bledy.append(f"{klucz}: {pole} niezgodny z rejestrem "
                             f"(lista {str(wpis.get(pole))[:12]}, "
                             f"rejestr {wart[:12]})")
        # OSTRZEŻENIE, nie błąd — i świadomie nie blokada. Decyzja, czy zmiana
        # polecenia unieważnia dowody z pilotażu, należy do człowieka; narzędzie
        # nie ma prawa jej podejmować w ciszy. Zmierzone: 10 z 74 kandydatów ma
        # dziś inne polecenie niż w zamrożonej karcie, w tym 5 z otwartą decyzją
        # (oni są zablokowani i tak) oraz 5 tylko luką procesu
        # (`brak_rozstrzygniecia` + `brak_slepej_recenzji`) — ci drudzy są
        # realnym ryzykiem, bo recenzent domykający im lukę dostałby werdykt
        # wystawiony pod tamtym, nie tym tekstem.
        dawny_prompt = wpis.get("prompt_z_karty_sha256")
        if dawny_prompt and dawny_prompt != oczekiwane["prompt_efektywny_sha256"]:
            ostrzezenia.append(
                f"{klucz}: dowody z pilotażu zebrane pod innym poleceniem "
                f"(karta {dawny_prompt[:12]}, dziś "
                f"{oczekiwane['prompt_efektywny_sha256'][:12]})")
        # Blokada dotyczaca oceny musi iść w parze z przypadkiem, którego pomiar
        # na tym drzewie jej NIE obalił. Zmierzone: wszystkie 34 przypadki
        # `false_pass` i 25 `false_reject` z nagrań są dziś zgodne z oczekiwaniem,
        # więc artefakt blokujący na samym statusie ogłasza dug gradra, którego nie
        # ma. Przypadek niemierzalny (`:niezmierzone`) blokadę utrzymuje uczciwie.
        if lista.get("pomiar", {}).get("wykonany"):
            pomiar_wpisu = {w.get("id"): w for w in wpis.get("pomiar_przypadki", [])}
            for blokada in wpis.get("blokada", []):
                if not blokada.startswith("rozstrzygniecie:") or ":niezmierzone" in blokada:
                    continue
                czesci = blokada.split(":")
                if len(czesci) < 3:                 # forma z `--bez-pomiaru`
                    continue
                case = pomiar_wpisu.get(czesci[1])
                if case is not None and case.get("zgodne"):
                    bledy.append(f"{klucz}: blokada `{blokada}` obalona pomiarem "
                                 f"przypadku {czesci[1]!r}")

        # Rodziny etykiet nie mogą się przenikać. Status decyzji wcisnięty w
        # `rozstrzygniecie:` albo w `rozjezd_nagrania` znika przy pierwszym zielonym
        # pomiarze — to dokładnie ten mechanizm, który ukrył 20 otwartych decyzji.
        # Kontrola jest lokalna (na stringu), bo `sprawdz` nie doczytuje nagrań i nie
        # może zależeć od artefaktu, którego uczciwość właśnie bada.
        etykiety = list(wpis.get("blokada", []))
        decyzje = {b.split(":")[1] for b in etykiety if b.startswith("decyzja:")}
        for blokada in etykiety:
            czesci = blokada.split(":")
            if blokada.startswith("decyzja:") and len(czesci) != 3:
                bledy.append(f"{klucz}: etykieta decyzji ma postać {blokada!r} "
                             f"(oczekiwano `decyzja:<przypadek>:<status>`)")
            elif czesci[0] in {"rozstrzygniecie", "pomiar"} and czesci[-1] in DECYZJE:
                bledy.append(f"{klucz}: `{blokada}` to status decyzji — nie wolno go "
                             f"zdejmować biegiem; ma etykietę `decyzja:`")
        for rozj in wpis.get("rozjezd_nagrania", []):
            if rozj.split(":")[-1] in DECYZJE:
                bledy.append(f"{klucz}: decyzja recenzji `{rozj}` nie może leżeć "
                             f"w `rozjezd_nagrania` jako obalona pomiarem")
        otwarte = wpis.get("recenzja_otwarta") or []
        if {o.get("przypadek") for o in otwarte} != decyzje:
            bledy.append(f"{klucz}: `recenzja_otwarta` "
                         f"{sorted(str(o.get('przypadek')) for o in otwarte)} nie pokrywa "
                         f"sie z blokadami `decyzja:` {sorted(decyzje)}")
        for o in otwarte:
            if "slepy" not in o:
                bledy.append(f"{klucz}: przypadek {o.get('przypadek')!r} w "
                             f"`recenzja_otwarta` bez pola `slepy` (werdykt moze byc "
                             f"`null` — jego brak nie moze)")
    if lista.get("rejestr_set_label") and lista["rejestr_set_label"] != biezacy_set:
        # Inna wersja rejestru nie jest błędem samym w sobie — lista może zamrażać
        # miniony zestaw. Zgłaszamy to jednak zawsze, bo ciche trzymanie starego
        # set_label to dokładnie ten rozjazd, którego kontrakt chce uniknąć.
        ostrzezenia.append(f"rejestr_set_label {lista['rejestr_set_label']} nie jest "
                           f"bieżącym {biezacy_set}")
    return bledy, ostrzezenia


@lru_cache(maxsize=1)
def compute_set_label() -> str:
    """`lru_cache` nie jest tu optymalizacją dla wygody.

    `compute_manifest()` wywołuje oceniacze na próbkach dla wszystkich 1786 zadań.
    Bez cache każde `sprawdz()` i każdy test liczył go od nowa — zmierzone: 17
    testów walidatora zajęło 272 s, z czego niemal całość to powtarzanie tego
    samego skrótu. Rejestr jest w procesie niezmienny, więc jedno liczenie na
    proces jest poprawne i wystarczające.
    """
    from localbench.tasks_version import compute_manifest
    return compute_manifest()["set_label"]


def podsumowanie(lista: dict) -> dict:
    kandydaci = lista.get("kandydaci", [])
    powody: dict[str, int] = {}
    for wpis in kandydaci:
        for b in wpis.get("blokada", []):
            powody[b] = powody.get(b, 0) + 1
    admitowani = [w["klucz"] for w in lista.get("admitowani", [])]
    return {
        "status": lista.get("status"),
        "kandydaci": len(kandydaci),
        "admitowani": len(admitowani),
        # Pkt 1 kontraktu: `experimental` jest DOPEŁNIENIEM listy przy danej
        # wersji rejestru i raportuje się osobno — nie jest to osobny zbiór
        # utrzymywany ręcznie, tylko reszta rejestru po odjęciu rdzenia.
        "eksperymentalne": len(get_tasks()) - len(admitowani),
        "gotowi_do_recenzji": sum(1 for w in kandydaci if not w.get("blokada")),
        # Ilu kandydatów ma dziś inne polecenie niż to, pod którym zebrano dowody.
        # Nie jest to blokada ani powód — jest to ostrzeżenie o jakości materiału.
        "z_inna_karta_promptu": sum(
            1 for w in kandydaci
            if w.get("prompt_z_karty_sha256")
            and w["prompt_z_karty_sha256"] != w.get("prompt_efektywny_sha256")),
        # Ile blokad przestałoby istnieć, gdyby ufać nagranemu statusowi zamiast
        # drzewa. Różnica tych dwóch liczb to dokładnie dug, którego nie ma.
        "blokada_z_pomiaru": sum(1 for w in kandydaci
                                 for b in w.get("blokada", [])
                                 if b.startswith("pomiar:")),
        "rozjezd_nagrania": sum(len(w.get("rozjezd_nagrania", [])) for w in kandydaci),
        # Dwie liczby, ktore trzeba czytac razem: `rozjezd_nagrania` to statusy
        # obralne pomiarem (historia dawnej rubryki), `decyzje_otwarte` to stan
        # recenzji, ktorego zaden bieg nie zdjema.
        "decyzje_otwarte": sum(len(w.get("recenzja_otwarta", [])) for w in kandydaci),
        "kandydaci_z_decyzja": sum(1 for w in kandydaci if w.get("recenzja_otwarta")),
        "pomiar_wykonany": lista.get("pomiar", {}).get("wykonany"),
        "powody_blokady": dict(sorted(powody.items(), key=lambda kv: (-kv[1], kv[0]))),
        "rejestr_set_label": lista.get("rejestr_set_label"),
        "polityka_oceny": lista.get("polityka_oceny"),
    }


def kolejka_decyzji(lista: dict) -> list[dict]:
    """Pozycje do decyzji recenzenta — bez gradów, z obu stranami sporu.

    Bierna agregacja: bierze `recenzja_otwarta` z artefaktu niczego nie dodajac.
    Nie jest to recenzja — kontrakt w `docs/walidacja-rdzenia.md` pkt 3 mowi wprost,
    ze samoocena modelu nie jest niezaleznym recenzentem. To material, zeby decyzja
    nie opierala sie na samej etykiecie statusu.
    """
    pozycje = []
    for wpis in lista.get("kandydaci", []):
        for o in wpis.get("recenzja_otwarta", []):
            pozycje.append({
                "klucz": wpis["klucz"],
                "przypadek": o.get("przypadek"),
                "status": o.get("status"),
                "slepy_recenzent": o.get("slepy"),
                "oczekiwane_z_karty": o.get("oczekiwane"),
                "score_dzis": o.get("score"),
                "wzorzec_sha256": wpis.get("wzorzec_sha256"),
                "prompt_efektywny_sha256": wpis.get("prompt_efektywny_sha256"),
                "prompt_z_karty_sha256": wpis.get("prompt_z_karty_sha256"),
                "pilote": wpis.get("pilote", []),
            })
    return sorted(pozycje, key=lambda p: (p["klucz"], str(p["przypadek"])))


def renderuj_kolejke(pozycje: list[dict]) -> str:
    """Markdown do odczytu przez recenzenta; jedna sekcja na kandydata."""
    po_kluczu: dict[str, list[dict]] = {}
    for p in pozycje:
        po_kluczu.setdefault(p["klucz"], []).append(p)
    linie = [
        "# Kolejka decyzji `core-v1`",
        "",
        f"Pozycji: {len(pozycje)} w {len(po_kluczu)} kandydatach. Zródło: "
        "`manifest/core-v1.json` → `recenzja_otwarta`; werdykt ślepy po uchwycie "
        "`sha256(f\"{key}:{case_id}\")[:16]` (`tools/audyt_pilot_rdzenia.py:104`).",
        "",
        "Pomiar NIE zdejmuje tych pozycji: we wszystkich dzisiejszy grader jest "
        "zgodny z kartą, a kartę właśnie kwestionuje recenzent.",
        "",
        "Kolumna `oczekiwane` to bariera, którą stosuje NARZĘDZIE: przypadek "
        "`reference` jest mierzony przez `reference_solution(task)` z progiem "
        "`pass`, a nie tekstem z karty (nagranie potrafi dla niego pisać "
        "`expected: full`). Werdykt ślepy liczony uchwytem przypadku, więc nie "
        "da się go pomylić z inną odpowiedzią tego samego zadania.",
        "",
    ]
    for klucz in sorted(po_kluczu):
        pozycje_klucza = po_kluczu[klucz]
        linie += [f"## `{klucz}`", "",
                  "| przypadek | oczekiwane | ślepy | grader dziś | status |",
                  "| --- | --- | --- | --- | --- |"]
        for p in pozycje_klucza:
            score = p["score_dzis"]
            linie.append(
                f"| `{p['przypadek']}` | {p['oczekiwane_z_karty']} | {p['slepy_recenzent']} "
                f"| {score if score is not None else '—'} | `{p['status']}` |")
        pil = sorted({x for p in pozycje_klucza for x in p.get("pilote", [])})
        linie += ["", "Pilotaże: " + (", ".join(f"`{x}`" for x in pil) or "brak"), ""]
    return "\n".join(linie) + "\n"


def _stan_autora() -> dict[tuple[str, str], dict]:
    """Stanowiska autora stanu z nagrań: `(klucz, przypadek) → wpis`.

    Autor orzeka `full` (albo `pending`) i podaje `reason`. To nie jest wyrocznia
    — dla ośmiu pozycji to jedyne zdanie o przedmiocie sporu, jakie w ogóle
    zapisano, więc recenzent bez tego dostaje samą etykietę statusu.
    """
    st: dict[tuple[str, str], dict] = {}
    for plik in sorted(AUDYTY.glob("pilot-rdzenia-*-decyzje-autora*.json")):
        for d in json.loads(plik.read_text(encoding="utf-8")).get("decisions", []):
            if d.get("key") and d.get("id"):
                st[(d["key"], d["id"])] = d
    return st


def _notka_recenzenta() -> dict[tuple[str, str], str]:
    """Notka ślepego recenzenta przy wpisie rozstrzygnięcia, o ile ją zapisano."""
    st: dict[tuple[str, str], str] = {}
    for partia in PILOTE:
        for plik in sorted(AUDYTY.glob(f"{partia}-rozstrzygniecia*.json")):
            znalezione: list[dict] = []
            _wejdz(json.loads(plik.read_text(encoding="utf-8")), "status", znalezione)
            for e in znalezione:
                note = e.get("review_note")
                if e.get("key") and e.get("id") and isinstance(note, str) and note.strip():
                    st[(e["key"], e["id"])] = note.strip()
    return st


def _plotno(tekst: str) -> str:
    """Blok ```, który nie może przebić się treścią.

    Długość ogrodzenia dobierana pod najdłuższy ciąg backticków w środku — to
    samo rozróżnienie, które kosztowało `test_0607`: treść odpowiedzi bywa kodem
    python i zawiera własne ```.
    """
    najd = max((len(m) for m in re.findall(r"`+", tekst)), default=0)
    ogrodzenie = "`" * max(3, najd + 1)
    return f"{ogrodzenie}\n{tekst}\n{ogrodzenie}"


def material_recenzji(lista: dict) -> list[dict]:
    """Obie strony sporu policzone na BIEŻCYM drzewie, z treścią.

    Czym różni się od `--kolejka`: tu jest pełny tekst — polecenie, odpowiedź
    będąca przedmiotem sporu i uzasadnienie oceny (`detail` z `_evaluate`), a
    artefakt celowo ich nie nosi (`odpowiedz` wypadła z manifestu, bo 74
    kandydatów robiło z niej 178 kB). Liczone na żywo, więc ten widoczek NIE jest
    artefaktem i nie może być: jego rolą jest pokazać, co grader robi dziś.

    Zawarcie oceny własnej byłoby tu oszustwem kontraktowym (pkt 3: samoocena
    modelu nie jest niezależnym recenzentem), więc narzędzie pokazuje fakty i
    milczy co do werdyktu.
    """
    from localbench.quality import _evaluate

    rejestry = {zad.key: zad for zad in get_tasks()}
    przypadki = _przypadki()
    autor = _stan_autora()
    notki = _notka_recenzenta()
    pozycje = []
    for p in kolejka_decyzji(lista):
        wpis = dict(p)
        dawny = p.get("prompt_z_karty_sha256")
        dzisiejszy = p.get("prompt_efektywny_sha256")
        wpis["polecenie_z_karty"] = ("brak karty" if not dawny
                                     else "identyczne" if dawny == dzisiejszy else "INNE")
        zad = rejestry.get(p["klucz"])
        if zad is None:
            wpis["blad"] = "klucz_nie_w_rejestrze"
            pozycje.append(wpis)
            continue
        przyp = next((c for c in przypadki.get(p["klucz"], [])
                      if c.get("id") == p["przypadek"]), None)
        if przyp is None:
            wpis["blad"] = "przypadek_nie_w_karcie"
            pozycje.append(wpis)
            continue
        tekst = _rozwiaz_przypadek(przyp, zad)
        wpis["zrodlo_tekstu"] = (przyp.get("zrodlo") or "karta (zamrożona odpowiedź)")
        wpis["polecenie"] = build_user_prompt(zad)
        wpis["odpowiedz"] = tekst
        if not tekst:
            wpis["blad"] = "brak_tekstu_do_oceny"
        else:
            try:
                score, detail = _evaluate(zad, tekst)
                wpis["score_zywo"] = round(float(score), 6)
                wpis["detail"] = str(detail)
            except Exception as exc:                                        # noqa: BLE001
                wpis["blad"] = f"oceniacz: {type(exc).__name__}: {exc}"
        klucz_pary = (p["klucz"], p["przypadek"])
        wpis["notka_recenzenta"] = notki.get(klucz_pary)
        wpis["decyzja_autora"] = (autor.get(klucz_pary) or {}).get("decision")
        wpis["uzasadnienie_autora"] = (autor.get(klucz_pary) or {}).get("reason")
        pozycje.append(wpis)
    return pozycje


def renderuj_material(pozycje: list[dict], meta: dict) -> str:
    """Markdown do druku dla recenzenta; jedna sekcja na sporną pozycję."""
    rozjazd = [p for p in pozycje
               if p.get("score_zywo") is not None and p.get("score_dzis") is not None
               and abs(float(p["score_zywo"]) - float(p["score_dzis"])) > 1e-9]
    braki = [p for p in pozycje if p.get("blad")]
    inna = [p for p in pozycje if p.get("polecenie_z_karty") == "INNE"]
    linie = [
        "# Materiał recenzji `core-v1` — pozycje z otwartą decyzją",
        "",
        f"Pozycji: {len(pozycje)} w {len({p['klucz'] for p in pozycje})} kandydatach. "
        f"Rejestr materiału: `{meta.get('rejestr_set_label')}`, polityka oceny "
        f"`{meta.get('polityka_oceny')}`.",
        "",
        "To NIE jest recenzja i nie zawiera żadnej oceny — kontrakt pkt 3 w "
        "`docs/walidacja-rdzenia.md` nie pozwala, żeby samoocena modelu była "
        "niezależnym recenzentem. Narzędzie dokłada tylko to, czego artefakt nie "
        "nosi celowo: treść polecenia, treść odpowiedzi będącej przedmiotem sporu "
        "i uzasadnienie, które grader wystawia DZIŚ.",
        "",
        "**Ostrzeżenie o pochodzeniu:** odpowiedzi są zamrożone w kartach "
        "pilotażu, a te zamrożono na innej wersji zestawu niż dzisiejszy rejestr "
        "(liczby w `docs/kolejka-recenzji-core-v1.md`). Zgodność z kartą nie jest "
        "więc wyrokiem o dzisiejszym poleceniu — jest wyrokiem na tamtym tekście, "
        "pod dzisiejszym ewaluatorem.",
        "",
        f"**Polecenie a tekst, pod którym powstał werdykt:** {len(inna)} z "
        f"{len(pozycje)} pozycji dotyczy zadania, którego polecenie zmieniło się od "
        "zamrożenia karty (`prompt_z_karty_sha256` ≠ `prompt_efektywny_sha256`). "
        "Dla nich ślepy werdykt jest zdaniem o tamtym brzmieniu: "
        + (", ".join(f"`{p['klucz']}/{p['przypadek']}`" for p in inna) or "brak"),
        "",
    ]
    if rozjazd:
        linie += ["**ROZJAZD z artefaktem:** dla poniższych pozycji żywy pomiar "
                  "wyszedł inaczej niż zamrożony w `manifest/core-v1.json` — "
                  "drzewo zmieniło się od `--wpisz` i materiał trzeba przeliczyć: "
                  + ", ".join(f"`{p['klucz']}/{p['przypadek']}`" for p in rozjazd), ""]
    if braki:
        linie += ["**Niezmierzone:** " + ", ".join(
            f"`{p['klucz']}/{p['przypadek']}` ({p['blad']})" for p in braki), ""]
    for p in pozycje:
        zgodnosc = ("—" if p.get("score_zywo") is None or p.get("score_dzis") is None
                    else ("ta sama" if abs(float(p["score_zywo"]) - float(p["score_dzis"])) <= 1e-9
                          else "INNA"))
        linie += [
            f"## `{p['klucz']}` / `{p['przypadek']}`",
            "",
            "| pole | wartość |",
            "| --- | --- |",
            f"| status z nagrania | `{p['status']}` |",
            f"| ślepy recenzent | {p['slepy_recenzent']} |",
            f"| oczekiwane (bariera narzędzia) | `{p['oczekiwane_z_karty']}` |",
            f"| grader dziś (artefakt) | {p['score_dzis']} |",
            f"| grader dziś (żywo) | {p.get('score_zywo', '—')} — {zgodnosc} |",
            f"| źródło tekstu | `{p.get('zrodlo_tekstu', '—')}` |",
            f"| odcisk promptu | `{p.get('prompt_efektywny_sha256')}` |",
            f"| odcisk wzorca | `{p.get('wzorzec_sha256')}` |",
            f"| polecenie w karcie vs dziś | **{p.get('polecenie_z_karty', '—')}** |",
            "",
            "### Polecenie, które widzi model (dzisiejsze)",
            "",
            _plotno(p.get("polecenie", "(brak)")),
            "",
            "### Przedmiot sporu: zamrożona odpowiedź",
            "",
            _plotno(p.get("odpowiedz") or f"(brak — {p.get('blad', 'nieznany')})"),
            "",
        ]
        if p.get("detail"):
            linie += ["### Uzasadnienie oceny, które grader wystawił DZIŚ", "",
                      _plotno(p["detail"]), ""]
        if p.get("blad"):
            linie += [f"> Nie zmierzono: `{p['blad']}`", ""]
        linie += [
            f"Notka ślepego recenzenta: {p['notka_recenzenta'] or '**brak**'}",
            "",
            f"Stanowisko autora stanu: `{p['decyzja_autora'] or 'brak wpisu'}`"
            + (f" — {p['uzasadnienie_autora']}" if p.get("uzasadnienie_autora") else ""),
            "",
        ]
    return "\n".join(linie) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Członkostwo rdzenia core-v1")
    ap.add_argument("--wpisz", action="store_true",
                    help="przelicz i zapisz manifest/core-v1.json")
    ap.add_argument("--check", action="store_true",
                    help="waliduj istniejący plik przeciw rejestrowi")
    ap.add_argument("--kolejka", action="store_true",
                    help="wypisz kolejke decyzji recenzenta (markdown, bez oceniania)")
    ap.add_argument("--material", action="store_true",
                    help="wypisz material recenzji: polecenie, zamrozona odpowiedz i "
                         "uzasadnienie oceny z dzisiejszego gradra (bez werdyktu)")
    ap.add_argument("--bez-pomiaru", action="store_true",
                    help="nie wywołuj oceniaczy; blokada liczona z nagrań (historyczne)")
    args = ap.parse_args()

    if args.wpisz:
        lista = zbuduj_liste(compute_set_label(), mierzyc=not args.bez_pomiaru)
        SCIEZKA_LISTY.write_text(json.dumps(lista, ensure_ascii=False, indent=2) + "\n",
                                 encoding="utf-8")
        print(json.dumps(podsumowanie(lista), ensure_ascii=False))
        return 0

    if args.kolejka:
        if not SCIEZKA_LISTY.exists():
            print("BŁĄD: brak manifest/core-v1.json", file=sys.stderr)
            return 1
        lista = json.loads(SCIEZKA_LISTY.read_text(encoding="utf-8"))
        pozycje = kolejka_decyzji(lista)
        print(renderuj_kolejke(pozycje))
        return 0

    if args.material:
        if not SCIEZKA_LISTY.exists():
            print("BŁĄD: brak manifest/core-v1.json", file=sys.stderr)
            return 1
        lista = json.loads(SCIEZKA_LISTY.read_text(encoding="utf-8"))
        print(renderuj_material(material_recenzji(lista), lista))
        return 0

    if args.check:
        if not SCIEZKA_LISTY.exists():
            print("BŁĄD: brak manifest/core-v1.json", file=sys.stderr)
            return 1
        lista = json.loads(SCIEZKA_LISTY.read_text(encoding="utf-8"))
        bledy, ostrzezenia = sprawdz(lista)
        print(json.dumps(podsumowanie(lista), ensure_ascii=False))
        for o in ostrzezenia:
            print(f"OSTRZEŻENIE: {o}")
        for b in bledy:
            print(f"BŁĄD: {b}", file=sys.stderr)
        return 1 if bledy else 0

    ap.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
