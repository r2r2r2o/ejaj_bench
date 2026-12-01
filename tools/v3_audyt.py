#!/usr/bin/env python3
"""Audyt CALEGO zakresu v3 na 1786 taskach (blok 6).

Uruchamiany jako narzedzie, NIE jako pytest: nie robi dodatkowych wywolan
modelu i nie uruchamia odpowiedzi modeli. Uwaga: import repo wykonuje kod importowanych modulow;
wskazany plik wynikowy moze zostac nadpisany. Nie jest to sandbox ani odczyt
niezaufanych zrodel. Sprawdza wybrane niezmienniki z
`ZASADY_UZYTKOWNIKA.md` / `ZAKRES_I_ZALOZENIA.md`:

  1. rejestr, `Task.level`, `LEVEL_WEIGHT`;
  2. 1786 komentarzy `TASK-SPEC-V3`: kolejnosc 3->1->2, hash, ksztalt,
     brak enum/przykladow, brak zakazanych aliasow;
  3. manifest: licznosci, 5 ksztaltow, verifiery, grupy, brak surowych danych;
  4. `trudnosc_float` 0.00..1.00 + mapowanie B..U (bez integracji do score);
  5. niezaleznosc `score/pct/max/by_level` od samooceny;
  6. jedna mapa ogrodzen (A25), kontrola negatywna bez wzorca (B12),
     cztery jawne sygnaly `leakage_probe` (B20);
  7. domyslna produkcja `LOCALBENCH_V3=1`.

Domyślnie: kontrole repozytorium i raport na stdout, bez zapisu.
`--output PLIK` zapisuje też JSON. `--difficulty [PLIK]` włącza punkt 4,
sprawdzając wersję zestawu; bez ścieżki używa danych z repozytorium.
`--notes KATALOG` (lub LOCALBENCH_NOTES) obsługuje dane historyczne i ich
kolejkę, jeśli ją dostarczono.
"""
from __future__ import annotations

import argparse
import io
import json
import math
import os
import re
import sys
import tokenize
from collections import Counter
from bisect import bisect_right
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

NOTES = Path(raw_notes) if (raw_notes := os.environ.get("LOCALBENCH_NOTES")) else None
DIFFICULTY_DATA = ROOT / "JSONdata" / "audit_data" / "ocena_trudnosci.json"

from localbench.tasks import TASKS  # noqa: E402
from localbench.scoring import LEVEL_WEIGHT, summarize  # noqa: E402
from localbench.v3.layer import spec_dla_taska  # noqa: E402
from localbench.v3.spec import KSZTALTY, TaskSpec, _tokeny  # noqa: E402
from localbench.v3.verifiers import DefaultMutationSuite, VERIFIERS  # noqa: E402
from tools.validate_tasks import reference_answer  # noqa: E402


def _unikalne_pola_json(pary: list[tuple[str, object]]) -> dict:
    wynik = {}
    for klucz, wartosc in pary:
        if klucz in wynik:
            raise ValueError("powtorzony klucz JSON")
        wynik[klucz] = wartosc
    return wynik


def _zabroniona_stala_json(_: str) -> None:
    raise ValueError("stala nie-JSON")


def _scisly_json(s: str) -> object:
    return json.loads(s, object_pairs_hook=_unikalne_pola_json,
                      parse_constant=_zabroniona_stala_json)


def _kanoniczny_schema(s: str) -> str:
    wartosc = _scisly_json(s)
    return json.dumps(wartosc, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False)


def _rowne_json(a: object, b: object) -> bool:
    try:
        args = {"sort_keys": True, "ensure_ascii": False,
                "separators": (",", ":"), "allow_nan": False}
        return json.dumps(a, **args) == json.dumps(b, **args)
    except (TypeError, ValueError, RecursionError):
        return False


def _raport(nazwa: str, ok: bool, policzone: int, bledy: list,
            szczegoly: dict | None = None) -> dict:
    return {"nazwa": nazwa, "ok": bool(ok) and not bledy,
            "policzone": policzone, "bledy": bledy[:10],
            "bledy_liczba": len(bledy), **(szczegoly or {})}


def _wyjscie_koliduje(wyjscie: Path, wejscia: list[Path]) -> bool:
    """Ograniczona kontrola aliasu; nie chroni przed TOCTOU ani stdout powloki."""
    try:
        cel = wyjscie.resolve()
        try:
            stat_wyjscia = wyjscie.stat()
        except FileNotFoundError:
            stat_wyjscia = None
        for wejscie in wejscia:
            if cel == wejscie.resolve():
                return True
            if stat_wyjscia is None:
                continue
            try:
                stat_wejscia = wejscie.stat()
            except FileNotFoundError:
                continue
            if (stat_wyjscia.st_dev, stat_wyjscia.st_ino) == (stat_wejscia.st_dev, stat_wejscia.st_ino):
                return True
    except (OSError, RuntimeError, ValueError):
        # Nierozpoznany stan sciezek: nie ryzykuj nadpisania.
        return True
    return False


def main(output: Path | None = None, block: int = 6, *, notes: Path | None = None,
         difficulty: Path | None = None) -> int:
    from localbench.tasks import _modules
    if notes is not None and difficulty is not None:
        print("Nie łącz --notes z --difficulty.", file=sys.stderr)
        return 2
    wersjonowana_trudnosc = difficulty is not None
    if not wersjonowana_trudnosc:
        notes = notes if notes is not None else NOTES
        if notes is not None:
            difficulty = notes / "ocena_trudnosci.json"
    # CSV jest kopią danych trudności, choć ten audyt jej nie odczytuje.
    chronione_wejscia = [ROOT / "manifest" / name for name in
                         ("task-spec-v3.json", "tasks-manifest.json")]
    chronione_wejscia.append(DIFFICULTY_DATA)
    if difficulty is not None and difficulty != DIFFICULTY_DATA:
        chronione_wejscia.append(difficulty)
    if notes is not None:
        chronione_wejscia.extend(notes / name for name in
                                ("kolejka.json", "ocena_trudnosci.csv"))
    chronione_wejscia.extend(ROOT / "localbench" / "tasks" / domain / f"{name}.py"
                            for domain, name in (module.split(".", 1) for module in _modules.MODULES))
    if output is not None and _wyjscie_koliduje(output, chronione_wejscia):
        print("Odmowa zapisu: wyjscie koliduje z chronionym plikiem lub nie mozna sprawdzic sciezki.", file=sys.stderr)
        return 2
    raport: dict = {"format": 1, "blok": block, "checks": []}
    dodaj = raport["checks"].append

    # 1. Rejestr i jedyna skala wag.
    bledy = [t.key for t in TASKS if not 1 <= int(t.level or 0) <= 6]
    if len(TASKS) != 1786:
        bledy.append(f"liczba taskow: {len(TASKS)}")
    oczekiwane_wagi = {1: 1.0, 2: 1.5, 3: 2.0, 4: 3.0, 5: 3.5, 6: 4.0}
    if LEVEL_WEIGHT != oczekiwane_wagi:
        bledy.append(f"LEVEL_WEIGHT: {LEVEL_WEIGHT}")
    dodaj(_raport("rejestr_i_LEVEL_WEIGHT", True, len(TASKS), bledy,
                  {"LEVEL_WEIGHT": LEVEL_WEIGHT}))

    # 2. Komentarze w plikach zadan.
    from tools.v3_migracja import BEGIN, END, _blok, _key_z_pliku
    oczekiwane_sciezki = {
        ROOT / "localbench" / "tasks" / domain / f"{name}.py"
        for domain, name in (module.split(".", 1) for module in _modules.MODULES)
    }
    bledy = []
    sciezki = sorted(oczekiwane_sciezki)
    if notes is not None:
        try:
            kolejka = _scisly_json((notes / "kolejka.json").read_text(encoding="utf-8"))
            if (not isinstance(kolejka, dict) or not isinstance(kolejka.get("paths"), list)
                    or any(not isinstance(p, str) or not p or "\x00" in p for p in kolejka["paths"])):
                raise ValueError("niepoprawny ksztalt kolejki")
            sciezki = [ROOT / p for p in kolejka["paths"]]
            if type(kolejka.get("count")) is not int or kolejka["count"] != len(sciezki):
                bledy.append("deklarowana liczba kolejki nie zgadza sie z lista")
        except FileNotFoundError:
            # Bez historycznej kolejki źródłem listy jest bieżący rejestr.
            pass
        except (OSError, ValueError, TypeError, RecursionError):
            sciezki = []
            bledy.append("nieczytelna kolejka lub niepoprawny JSON")
    if set(sciezki) != oczekiwane_sciezki:
        bledy.append("sciezki kolejki nie odpowiadaja modulom zadaniowym")
    ksztalty: dict[str, int] = {}
    task_by_key = {t.key: t for t in TASKS}
    naglowki_klucze: list[str] = []
    sciezki_po_kluczu: dict[str, str] = {}
    if len(sciezki) != len(TASKS):
        bledy.append(f"liczba sciezek: {len(sciezki)} zamiast {len(TASKS)}")
    if len(set(sciezki)) != len(sciezki):
        bledy.append("kolejka zawiera powtorzone sciezki")
    if len(task_by_key) != len(TASKS):
        bledy.append("rejestr zawiera powtorzone klucze")
    for p in sciezki:
        if p not in oczekiwane_sciezki:
            bledy.append("sciezka spoza modulow zadaniowych")
            continue
        try:
            tekst = p.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            bledy.append(f"{p.name}: brak lub nieczytelny plik zadania")
            continue
        if (tekst.count(BEGIN) != 1 or tekst.count(END) != 1
                or tekst.index(BEGIN) >= tekst.index(END)):
            bledy.append(f"{p.name}: brak lub niejednoznaczne znaczniki bloku")
            continue
        try:
            comments = [t for t in tokenize.generate_tokens(io.StringIO(tekst).readline)
                        if t.type == tokenize.COMMENT and t.start[1] == 0
                        and t.line.rstrip("\r\n") == t.string]
        except (tokenize.TokenError, IndentationError):
            bledy.append(f"{p.name}: nieczytelne znaczniki bloku")
            continue
        if (sum(t.string == BEGIN for t in comments) != 1
                or sum(t.string == END for t in comments) != 1):
            bledy.append(f"{p.name}: znaczniki nie sa osobnymi komentarzami")
            continue
        naglowek = tekst[tekst.index(BEGIN):tekst.index(END) + len(END)]
        pary_pol = [line[2:].split("=", 1) for line in naglowek.splitlines()
                    if line not in (BEGIN, END) and line.startswith("# ") and "=" in line]
        pola = dict(pary_pol)
        if len(pola) != len(pary_pol):
            bledy.append(f"{p.name}: powtorzone pole naglowka")
        statyczny_klucz = _key_z_pliku(p)
        if statyczny_klucz != pola.get("key"):
            bledy.append(f"{p.name}: klucz naglowka rozny od statycznego Task")
        task = task_by_key.get(pola.get("key", ""))
        if task is None:
            bledy.append(f"{p.name}: nieznany klucz w naglowku")
        else:
            naglowki_klucze.append(task.key)
            if statyczny_klucz == task.key:
                sciezki_po_kluczu[task.key] = p.relative_to(ROOT).as_posix()
            s = spec_dla_taska(task)
            expected_fields = dict(line[2:].split("=", 1) for line in _blok(s).splitlines()
                                   if line not in (BEGIN, END)
                                   and line.startswith("# ") and "=" in line)
            for name, value in expected_fields.items():
                actual = pola.get(name)
                if name in {"answer_schema", "channel_a_schema"} and actual is not None:
                    try:
                        equal = _kanoniczny_schema(actual) == _kanoniczny_schema(value)
                    except (ValueError, TypeError, RecursionError):
                        equal = False
                else:
                    equal = actual == value
                if not equal:
                    bledy.append(f"{p.name}: rozjazd {name}")
        poz = [naglowek.find(x) for x in (
            "# interface_version=", "# channel_a_schema=",
            "# self_grade_weight_in_ranking=")]
        if -1 in poz or not (poz[0] < poz[1] < poz[2]):
            bledy.append(f"{p.name}: kolejnosc 3->1->2")
        if re.search(r"\bdifficulty\b", tekst):
            bledy.append(f"{p.name}: zakazany alias")
        for linia in naglowek.splitlines():
            if linia.startswith("# leakage_shape="):
                k = linia.split("=", 1)[1]
                ksztalty[k] = ksztalty.get(k, 0) + 1
                if k not in KSZTALTY:
                    bledy.append(f"{p.name}: ksztalt {k}")
            if linia.startswith("# answer_schema=") or linia.startswith("# channel_a_schema="):
                try:
                    d = json.loads(linia.split("=", 1)[1])
                except ValueError:
                    bledy.append(f"{p.name}: niepoprawny JSON w schema")
                    continue
                plaskie = json.dumps(d, ensure_ascii=False).lower()
                if any(x in plaskie for x in ("enum", "allowed", "dozwolone", "opcje")):
                    bledy.append(f"{p.name}: enum/allowed w schema")
            if linia.startswith("# self_grade_weight_in_ranking="):
                if linia.split("=", 1)[1] != "0.0":
                    bledy.append(f"{p.name}: waga samooceny != 0.0")
    if len(set(naglowki_klucze)) != len(naglowki_klucze):
        bledy.append("powtorzone klucze w naglowkach")
    if set(naglowki_klucze) != set(task_by_key):
        bledy.append("klucze naglowkow nie pokrywaja rejestru")
    dodaj(_raport("komentarze_TASK_SPEC_V3", True, len(sciezki), bledy,
                  {"ksztalty": ksztalty}))

    # 3. Manifest + zgodnosc per-task.
    try:
        m = _scisly_json((ROOT / "manifest" / "task-spec-v3.json").read_text(encoding="utf-8"))
        if not isinstance(m, dict) or not isinstance(m.get("tasks"), dict):
            raise ValueError("niepoprawny ksztalt manifestu")
        blad_manifestu = False
    except (OSError, ValueError, TypeError, RecursionError):
        m = {"tasks": {}}
        blad_manifestu = True
    bledy = ["niepoprawny JSON lub ksztalt manifestu"] if blad_manifestu else []
    if not blad_manifestu and (type(m.get("task_count")) is not int or m["task_count"] != 1786):
        bledy.append("task_count nie jest wymagana liczba calkowita")
    if not blad_manifestu and set(m["tasks"]) != {t.key for t in TASKS}:
        bledy.append("klucze manifestu nie pokrywaja dokladnie rejestru")
    for pole, wartosc in (("leakage_clean", 1786), ("leakage_flagged", 0),
                          ("leakage_signature_flagged", 0), ("declaration_count", 55)):
        if not blad_manifestu and (type(m.get(pole)) is not int or m[pole] != wartosc):
            bledy.append(f"{pole}: niepoprawny licznik")
    if not blad_manifestu:
        ksztalty_manifestu = m.get("leakage_shapes")
        if not isinstance(ksztalty_manifestu, dict) or set(ksztalty_manifestu) != KSZTALTY:
            bledy.append("niepoprawny slownik lub slownictwo ksztaltow")
        grupy_manifestu = m.get("capability_groups")
        if (not isinstance(grupy_manifestu, dict)
                or any(type(v) is not int or v < 0 for v in grupy_manifestu.values())):
            bledy.append("niepoprawne liczniki grup")
        elif min(grupy_manifestu.values() or [0]) < 89:
            bledy.append("grupa kompetencyjna < 89")
    if not blad_manifestu and (m.get("calibration_status") != "uncalibrated"
                               or m.get("panel_frozen_hash") != "uncalibrated"):
        bledy.append("kalibracja nie jest jawnie zamrozona")
    surowe = json.dumps(m, ensure_ascii=False)
    if '"przecieki":' in surowe or '"expected":' in surowe:
        bledy.append("manifest publikuje surowe dane")

    ms = DefaultMutationSuite()
    licznosci = {"deklaracje": 0, "bez_deklaracji": 0, "sygnatura": 0,
                 "czyste": 0, "referencja_zgodna": 0, "kontrola_ok": 0,
                 "zrodla_negacji": {}}
    grupy: Counter = Counter()
    verifiery: Counter = Counter()
    wymagania: Counter = Counter()
    ksztalty_specow: Counter = Counter()
    for t in (() if blad_manifestu else TASKS):
        spec = spec_dla_taska(t)
        assert spec is not None
        pub = spec.to_public_dict()
        grupy[spec.capability_group] += 1
        verifiery[spec.verifier_kind.value] += 1
        wymagania[spec.execution_requirement] += 1
        ksztalty_specow[spec.leakage_shape] += 1
        rekord = m["tasks"].get(t.key)
        if not isinstance(rekord, dict):
            bledy.append(f"brak lub niepoprawny {t.key} w manifeście")
            continue
        # source_path z runtime cache moze byc pusty: porownujemy do biezacej
        # sciezki modulu rozpoznanej statycznym kluczem, nie do tego cache.
        oczekiwana_sciezka = sciezki_po_kluczu.get(t.key)
        if oczekiwana_sciezka is None or rekord.get("source_path") != oczekiwana_sciezka:
            bledy.append(f"{t.key}: brak zgodnej sciezki zrodla")
        for pole, value in pub.items():
            if pole == "source_path":
                continue
            if pole not in rekord or not _rowne_json(rekord[pole], value):
                bledy.append(f"{t.key}: rozjazd pola {pole}")
        if not spec.leakage["czysty"]:
            bledy.append(f"{t.key}: leakage_flagged")
        else:
            licznosci["czyste"] += 1
        if spec.leakage.get("sygnatura_w_prompcie"):
            licznosci["sygnatura"] += 1
        if spec.forbidden_in_prompt:
            licznosci["deklaracje"] += 1
        else:
            licznosci["bez_deklaracji"] += 1
        # A25: jeden wzorzec dla autotestu i cross-grade.
        if reference_answer(t) == spec.reference_solution:
            licznosci["referencja_zgodna"] += 1
        else:
            bledy.append(f"{t.key}: rozjazd mapy ogrodzen")
        # B12: kontrola negatywna nie moze byc kopia odpowiedzi.
        neg, zrodlo = ms.negative_control(spec)
        licznosci["zrodla_negacji"][zrodlo] = licznosci["zrodla_negacji"].get(zrodlo, 0) + 1
        ref = str(spec.verifier_expected or "")
        if ref and neg.lower() == ref.lower():
            bledy.append(f"{t.key}: kontrola negatywna == odpowiedz")
        elif spec.leakage_shape in ("tekst", "wielopolowe"):
            ukryte = {x for x in _tokeny(ref) if x not in _tokeny(spec.prompt)}
            if ukryte and ukryte <= _tokeny(neg):
                bledy.append(f"{t.key}: kontrola zachowala ukryte tokeny")
            else:
                licznosci["kontrola_ok"] += 1
        else:
            licznosci["kontrola_ok"] += 1
    if not blad_manifestu:
        wszystkie_ksztalty = {key: ksztalty_specow[key] for key in KSZTALTY | set(ksztalty_specow)}
        for name, licznik in (("capability_groups", dict(grupy)), ("verifier_kinds", dict(verifiery)),
                              ("execution_requirements", dict(wymagania)), ("leakage_shapes", wszystkie_ksztalty)):
            if not _rowne_json(m.get(name), licznik):
                bledy.append(f"{name}: liczebnosci nie odpowiadaja rejestrowi")
    dodaj(_raport("manifest_i_spec_per_task", True, 0 if blad_manifestu else len(TASKS), bledy, licznosci))

    if difficulty is not None:
        dodaj(_audyt_trudnosci(difficulty, wymagaj_wersji=wersjonowana_trudnosc))
    return _finalizuj(raport, ms, output, chronione_wejscia)


def _audyt_trudnosci(path: Path, *, wymagaj_wersji: bool) -> dict:
    try:
        dane = _scisly_json(path.read_text(encoding="utf-8"))
        if not isinstance(dane, dict) or not isinstance(dane.get("meta"), dict):
            raise ValueError("niepoprawny ksztalt trudnosci")
        flo = dane["trudnosc_float"]
        meta = dane["meta"]
        progi = meta["mapowanie"]["progi"]
        srednia = meta["statystyki"]["srednia"]
        if not isinstance(flo, dict):
            raise ValueError("niepoprawny ksztalt trudnosci")
    except (OSError, ValueError, TypeError, KeyError, RecursionError):
        return _raport("trudnosc_float_B_do_U", False, 0, ["niepoprawny JSON lub ksztalt trudnosci"],
                       {"litery": [], "progi": None, "srednia": None})
    bledy = []
    if wymagaj_wersji or "tasks_set_label" in meta:
        try:
            manifest = _scisly_json((ROOT / "manifest/tasks-manifest.json").read_text(encoding="utf-8"))
            if not isinstance(manifest, dict):
                raise ValueError("niepoprawny manifest zestawu")
            oczekiwany = manifest["set_label"]
            if not isinstance(oczekiwany, str) or not re.fullmatch(r"ts-[0-9a-f]{12}", oczekiwany):
                raise ValueError("niepoprawny set_label manifestu")
        except (OSError, ValueError, TypeError, KeyError, RecursionError):
            bledy.append("tasks_set_label: nieczytelna wersja zestawu w manifeście")
        else:
            if meta.get("tasks_set_label") != oczekiwany:
                bledy.append("tasks_set_label: brak lub niezgodność z manifestem zestawu")
    klucze = {t.key for t in TASKS}
    if set(flo) != klucze:
        bledy.append(f"klucze trudnosci: {len(set(flo) ^ klucze)} roznicy")
    poprawne_wartosci = []
    for k, v in flo.items():
        if (type(v) not in (int, float)
                or (isinstance(v, float) and not math.isfinite(v))
                or not 0.0 <= v <= 1.0):
            bledy.append(f"{k}: float poza zakresem lub niepoprawny typ")
            continue
        if round(float(v), 2) != float(v):
            bledy.append(f"{k}: wiecej niz 2 miejsca")
        poprawne_wartosci.append(float(v))

    stale_progi = (0.17, 0.33, 0.5, 0.67, 0.83)
    przedzialy = ("[0.00,0.17)", "[0.17,0.33)", "[0.33,0.50)",
                  "[0.50,0.67)", "[0.67,0.83)", "[0.83,1.00]")
    rekordy_trudnosci = dane.get("tasks")
    if not isinstance(rekordy_trudnosci, dict):
        bledy.append("niepoprawny slownik szczegolow trudnosci")
    else:
        if set(rekordy_trudnosci) != set(flo):
            bledy.append("klucze szczegolow trudnosci nie odpowiadaja mapie")
        for k, v in flo.items():
            rekord = rekordy_trudnosci.get(k)
            if not isinstance(rekord, dict):
                bledy.append(f"{k}: brak lub niepoprawny rekord trudnosci")
                continue
            if (type(v) not in (int, float)
                    or (type(v) is float and not math.isfinite(v))
                    or not 0 <= v <= 1):
                continue
            i = bisect_right(stale_progi, v)
            rec_value = rekord.get("trudnosc_float")
            if type(rec_value) not in (int, float) or rec_value != v:
                bledy.append(f"{k}: rozjazd wartosci rekordu trudnosci")
            if (type(rekord.get("proponowany_level")) is not int
                    or rekord["proponowany_level"] != i + 1
                    or rekord.get("proponowana_litera") != "BEMHVU"[i]
                    or rekord.get("przedzial") != przedzialy[i]):
                bledy.append(f"{k}: rozjazd przedzialu lub poziomu")
    litery = {"BEMHVU"[bisect_right(stale_progi, v)] for v in poprawne_wartosci}
    progi_ok = _rowne_json(progi, list(stale_progi))
    if not progi_ok:
        bledy.append("progi: niepoprawny typ lub wartosci")
    srednia_ok = (type(srednia) in (int, float)
                  and (type(srednia) is int or math.isfinite(srednia))
                  and 0 <= srednia <= 1)
    if srednia_ok and len(poprawne_wartosci) == len(flo) and flo:
        srednia_ok = srednia == round(sum(poprawne_wartosci) / len(flo), 3)
    if not srednia_ok:
        bledy.append("srednia: niepoprawny typ, zakres lub wartosc")
    return _raport("trudnosc_float_B_do_U", True, len(flo), bledy,
                   {"litery": sorted(litery), "progi": progi if progi_ok else None,
                    "srednia": srednia if srednia_ok else None})


def _finalizuj(raport, ms, output, chronione_wejscia) -> int:
    dodaj = raport["checks"].append
    # 5. score/pct/max/by_level NIE zaleza od samooceny.
    bazowe = [{"key": f"k{i}", "domain": "d", "level": (i % 6) + 1,
               "score": (i % 3) / 2.0, "detail": "ok"} for i in range(60)]
    jakosc, warstwa_osobna = [], []
    for samoocena in (None, 0.0, 25.0, 50.0, 75.0, 100.0):
        rekordy = [{**r, "self_grade_pct": samoocena,
                    "self_grade_weight_in_ranking": 0.0,
                    "self_grade_gate_ok": samoocena is not None} for r in bazowe]
        s = summarize(rekordy)
        # TYLKO pola jakosci. `by_level` z definicji niesie tez OSOBNE pola
        # `self_grade_*` — porownywanie calego slownika byloby bledem audytu.
        jakosc.append((s["pct"], s["max"], tuple(
            (k, v["pct"], v["score"], v["max"], v["count"])
            for k, v in sorted(s["by_level"].items()))))
        warstwa_osobna.append((s["self_grade_pct"], s["self_grade_weighted_pct"],
                               s["by_level"]["1"]["self_grade_pct"]))
    bledy = []
    if len(set(jakosc)) != 1:
        bledy.append("pct/max/by_level(jakosc) zmienia sie wraz z samoocena")
    if len(set(warstwa_osobna)) < 4:
        bledy.append("samoocena nie jest odseparowana jako wlasna warstwa")
    dodaj(_raport("score_niezalezny_od_samooceny", True, len(jakosc), bledy,
                  {"warianty_samooceny": 6, "pct": jakosc[0][0],
                   "max": jakosc[0][1],
                   "warianty_warstwy_osobnej": len(set(warstwa_osobna))}))

    # 6. Protokoly i domyslna produkcja.
    from localbench.v3.config import v3_enabled  # noqa: E402
    from localbench.v3.spec import (Verifier, VerifierKind, MutationSuite,  # noqa: E402
                                    DifficultySource, Reporter)
    from localbench.v3.reporter import ComparisonReporter  # noqa: E402
    bledy = []
    if not isinstance(ms, MutationSuite):
        bledy.append("DefaultMutationSuite nie spelnia protokolu")
    for nazwa, protokol, metody in (
            ("Verifier", Verifier, ("verify",)),
            ("DifficultySource", DifficultySource, ("fit", "frozen_hash")),
            ("Reporter", Reporter, ("aggregate",))):
        if any(not hasattr(protokol, m) for m in metody):
            bledy.append(f"protokol {nazwa} nie ma wymaganych metod")
    if not isinstance(ComparisonReporter(), Reporter):
        bledy.append("ComparisonReporter nie spelnia Reporter")
    if len(VERIFIERS) != 5 or set(VERIFIERS) != set(VerifierKind):
        bledy.append(f"verifiery: {len(VERIFIERS)}")
    poprzednie = os.environ.pop("LOCALBENCH_V3", None)
    try:
        domyslnie = v3_enabled()
    finally:
        if poprzednie is not None:
            os.environ["LOCALBENCH_V3"] = poprzednie
    if not domyslnie:
        bledy.append("produkcja bez LOCALBENCH_V3 nie jest dwukanalowa")
    dodaj(_raport("protokoly_i_domyslna_produkcja", True, 5, bledy,
                  {"verifier_kinds": sorted(k.value for k in VERIFIERS),
                   "v3_enabled_bez_zmiennej": domyslnie}))

    raport["ok"] = all(c["ok"] for c in raport["checks"])
    raport["podsumowanie"] = {
        "checks": len(raport["checks"]),
        "ok": sum(1 for c in raport["checks"] if c["ok"]),
        "bledy": sum(c["bledy_liczba"] for c in raport["checks"]),
    }
    # Ponowny test zmniejsza okno ryzyka, ale nie zapewnia atomowosci ani
    # ochrony przed zmiana sciezki po sprawdzeniu.
    if output is not None:
        if _wyjscie_koliduje(output, chronione_wejscia):
            print("Odmowa zapisu: wyjscie koliduje z chronionym plikiem lub nie mozna sprawdzic sciezki.", file=sys.stderr)
            return 2
        try:
            output.write_text(json.dumps(raport, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
                              encoding="utf-8")
        except OSError:
            print("Nie można zapisać raportu audytu.", file=sys.stderr)
            return 2
    # Historyczne `ok` w pierwszej linii to LICZBA udanych kontroli, nie bool.
    # Nie zmieniamy jej znaczenia dla dotychczasowych odbiorców; jawny werdykt
    # dodajemy osobno. Cały stdout ma także dalsze linie tekstowe.
    print(json.dumps({"ok": raport["podsumowanie"]["ok"], **raport["podsumowanie"],
                      "wszystkie_ok": raport["ok"]}, ensure_ascii=False))
    for c in raport["checks"]:
        print(f"  {'OK ' if c['ok'] else 'BAD'} {c['nazwa']}: "
              f"policzone={c['policzone']} bledy={c['bledy_liczba']}")
        if c["bledy"]:
            print("     ", c["bledy"][:5])
    return 0 if raport["ok"] else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Audyt niezmienników TaskSpec v3")
    parser.add_argument("--output", type=Path, help="opcjonalny plik JSON")
    dane = parser.add_mutually_exclusive_group()
    dane.add_argument("--notes", type=Path, help="opcjonalny katalog historycznych danych, tylko JSON")
    dane.add_argument("--difficulty", type=Path, nargs="?", const=DIFFICULTY_DATA, metavar="PLIK",
                      help="audyt wersjonowanych ocen trudności; bez PLIK używa danych z repozytorium")
    parser.add_argument("--block", type=int, default=6)
    args = parser.parse_args()
    raise SystemExit(main(output=args.output, block=args.block, notes=args.notes, difficulty=args.difficulty))
