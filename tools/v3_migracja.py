#!/usr/bin/env python3
"""Przenośny generator manifestu v3 i jawne tryby historycznej migracji.

Użycie:
    python3 tools/v3_migracja.py --check
    python3 tools/v3_migracja.py --manifest
    python3 tools/v3_migracja.py --notes KATALOG --dry-run

Tryby --init, --run-block, --dry-run i --status wymagają jawnego katalogu
operatora (--notes lub LOCALBENCH_NOTES). Nie są częścią bramki wydania.

Kolejność w KAŻDYM pliku jest zamrożona: 3 (TaskSpec) -> 1 (dwukanałowość)
-> 2 (samoocena). Narzędzie dodaje tylko jawny, deklaratywny komentarz
`TASK-SPEC-V3`; nie zmienia promptu, evaluatora ani punktacji.

Poprawka po bloku 1: `--run-block` NIE inkrementuje już `blok`, nie nadpisuje
`blok_start_epoch/deadline` ani nie zmienia `status` w `stan.json`. Stan bloku
jest własnością operatora; sterownik zapisuje wyłącznie `kolejka.cursor`,
`task_files_zmienione`, `ostatni_wynik` oraz osobny `migration_state.json`.
`--dry-run` nie zapisuje plików zadań ani stanu migracji i nie można go łączyć
z `--init` ani `--manifest`. Interpreter może tworzyć cache bytecode; import
kodu z niezaufanego repo może wykonywać dowolne operacje. Każdy plik musi mieć
jedno statyczne wywołanie `Task` z jawnym
niepustym tekstowym `key`. Brak TaskSpec, niezgodna ścieżka lub uszkodzone
znaczniki powodują odmowę przed zapisem bieżącego pliku. Nie jest to
transakcja: pliki przetworzone wcześniej w tym samym bloku mogą być już zapisane,
podczas gdy stan kursora pozostanie stary; nie ma gwarancji trwałości ani ochrony
przed podmianą kolejki/plików. Używać wyłącznie z zaufaną kolejką i katalogiem.
`status` nie blokuje uruchomienia, a przeszły `blok_deadline_epoch` uruchamia
nowe okno 45 min zamiast odmowy; operator odpowiada za zgodę i właściwy termin.
"""
from __future__ import annotations

import argparse
import ast
import io
import json
import os
import sys
import time
import tokenize
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAN = Path("stan.json")
KOLEJKA = Path("kolejka.json")
MIGRATION_STATE = Path("migration_state.json")
MANIFEST = ROOT / "manifest" / "task-spec-v3.json"
BEGIN = "# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ==="
END = "# === TASK-SPEC-V3 END ==="

sys.path.insert(0, str(ROOT))


def _moduly() -> list[Path]:
    from localbench.tasks import _modules
    out = []
    for m in _modules.MODULES:
        dom, nazwa = m.split(".", 1)
        p = ROOT / "localbench" / "tasks" / dom / f"{nazwa}.py"
        if p.exists():
            out.append(p)
    return sorted(out, key=lambda p: p.relative_to(ROOT).as_posix())


def _key_z_pliku(path: Path) -> str:
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except (OSError, SyntaxError):
        return ""
    calls = [node for node in ast.walk(tree) if isinstance(node, ast.Call)
             and (getattr(node.func, "id", None) or getattr(node.func, "attr", None)) == "Task"]
    if len(calls) != 1:
        return ""
    keys = [kw.value for kw in calls[0].keywords if kw.arg == "key"]
    if len(keys) != 1 or not isinstance(keys[0], ast.Constant):
        return ""
    value = keys[0].value
    return value if isinstance(value, str) and value else ""


def _spec_po_key() -> dict:
    from localbench.tasks import TASKS
    from localbench.v3.spec import TaskSpec
    sciezki = {_key_z_pliku(p): p.relative_to(ROOT).as_posix() for p in _moduly()}
    if "" in sciezki or set(sciezki) != {t.key for t in TASKS}:
        raise ValueError("Nie udało się powiązać wszystkich modułów z kluczami rejestru")
    return {t.key: TaskSpec.from_task(t, source_path=sciezki[t.key])
            for t in TASKS}


def _blok(spec) -> str:
    from localbench.v3.spec import channel_a_schema
    pub = spec.to_public_dict()
    schema = json.dumps(pub["answer_schema"], ensure_ascii=False,
                        sort_keys=True, separators=(",", ":"))
    kanal_a = json.dumps(channel_a_schema(spec), ensure_ascii=False,
                         sort_keys=True, separators=(",", ":"))
    return "\n".join([
        BEGIN,
        f"# interface_version={pub['interface_version']}",
        f"# key={pub['key']}",
        f"# verifier_kind={pub['verifier_kind']}",
        f"# execution_requirement={pub['execution_requirement']}",
        f"# capability_group={pub['capability_group']}",
        f"# answer_schema={schema}",
        f"# answerable={str(pub['answerable']).lower()}",
        f"# answerability_status={pub['answerability_status']}",
        f"# calibration_status={pub['calibration_status']}",
        f"# channel_a_schema={kanal_a}",
        "# self_grade_weight_in_ranking=0.0",
        "# self_grade_context_requirement=context_cleared",
        f"# forbidden_in_prompt_sha256={pub['forbidden_in_prompt_sha256']}",
        f"# leakage_clean={str(bool(pub['leakage'].get('czysty'))).lower()}",
        f"# leakage_shape={pub['leakage_shape']}",
        END,
        "",
    ])


def init() -> None:
    sciezki = [p.relative_to(ROOT).as_posix() for p in _moduly()]
    # Kursor identyfikuje pozycję w konkretnej kolejce, a nie liczbę
    # uniwersalną: nie przypisuj go nowemu porządkowi ani zbiorowi plików.
    stan = json.loads(STAN.read_text(encoding="utf-8"))
    if not isinstance(stan, dict) or not isinstance(stan.get("kolejka"), dict):
        raise RuntimeError("niepoprawny stan kolejki")
    cursor = stan["kolejka"].get("cursor")
    if type(cursor) is not int or not 0 <= cursor <= len(sciezki):
        raise RuntimeError("niepoprawny cursor kolejki")
    if cursor:
        try:
            poprzednia = json.loads(KOLEJKA.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, ValueError) as exc:
            raise RuntimeError("brak poprawnej dotychczasowej kolejki") from exc
        if not isinstance(poprzednia, dict) or poprzednia.get("paths") != sciezki:
            raise RuntimeError("zmieniona kolejka przy niezerowym cursorze")
    KOLEJKA.parent.mkdir(parents=True, exist_ok=True)
    KOLEJKA.write_text(json.dumps({
        "order": "leksykograficznie po sciezce",
        "count": len(sciezki),
        "paths": sciezki,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    stan["kolejka"]["task_files_total"] = len(sciezki)
    STAN.write_text(json.dumps(stan, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"init: {len(sciezki)} plikow zadan -> {KOLEJKA}")


def manifest_data() -> dict:
    from localbench.v3.spec import KSZTALTY

    specs = _spec_po_key()
    return {
        "format": 1,
        "interface_version": "task-spec-v3",
        "calibration_status": "uncalibrated",
        "panel_frozen_hash": "uncalibrated",
        "kolejnosc_w_pliku": "3->1->2",
        "task_count": len(specs),
        "verifier_kinds": dict(Counter(s.verifier_kind.value for s in specs.values())),
        "execution_requirements": dict(Counter(s.execution_requirement for s in specs.values())),
        "capability_groups": dict(Counter(s.capability_group for s in specs.values())),
        # Zamrozone slownictwo: jawnie takze ksztalty o licznosci 0.
        "leakage_shapes": {k: sum(1 for s in specs.values()
                                  if s.leakage_shape == k)
                           for k in sorted(KSZTALTY)},
        "declaration_count": sum(1 for s in specs.values() if s.forbidden_in_prompt),
        "leakage_clean": sum(1 for s in specs.values() if s.leakage.get("czysty")),
        "leakage_flagged": sum(1 for s in specs.values() if not s.leakage.get("czysty")),
        "leakage_signature_flagged": sum(
            1 for s in specs.values() if s.leakage.get("sygnatura_w_prompcie")),
        "tasks": {k: s.to_public_dict() for k, s in sorted(specs.items())},
    }


def manifest() -> None:
    dane = manifest_data()
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text(json.dumps(dane, ensure_ascii=False, indent=2, sort_keys=True),
                        encoding="utf-8")
    print(json.dumps({k: dane[k] for k in
                      ("task_count", "verifier_kinds", "capability_groups",
                       "leakage_clean", "leakage_flagged")},
                     ensure_ascii=False, indent=2))


def check_manifest() -> int:
    from localbench.result_reader import _wczytaj_json

    expected = manifest_data()
    try:
        actual = _wczytaj_json(str(MANIFEST), unique_keys=True)
        agreed = (json.dumps(actual, sort_keys=True, allow_nan=False)
                  == json.dumps(expected, sort_keys=True, allow_nan=False))
    except (OSError, ValueError, RecursionError):
        agreed = False
    print(json.dumps({"zgodny": agreed, "task_count": expected["task_count"]}))
    return 0 if agreed else 1


def run_block(*, dry_run: bool = False) -> None:
    stan = json.loads(STAN.read_text(encoding="utf-8"))
    dokument_kolejki = json.loads(KOLEJKA.read_text(encoding="utf-8"))
    if not isinstance(dokument_kolejki, dict) or not isinstance(dokument_kolejki.get("paths"), list):
        raise RuntimeError("niepoprawna kolejka")
    kolejka = dokument_kolejki["paths"]
    normalized = []
    for rel in kolejka:
        if not isinstance(rel, str) or not rel or "\x00" in rel:
            raise RuntimeError("niepoprawna sciezka w kolejce")
        path = Path(rel)
        if path.is_absolute() or not path.parts or ".." in path.parts:
            raise RuntimeError("niepoprawna sciezka w kolejce")
        normalized.append(path)
    if len(set(normalized)) != len(normalized):
        raise RuntimeError("powtorzona sciezka w kolejce")
    if not isinstance(stan, dict) or not isinstance(stan.get("kolejka"), dict):
        raise RuntimeError("niepoprawny stan kolejki")
    cursor = stan["kolejka"].get("cursor")
    if type(cursor) is not int or not 0 <= cursor <= len(kolejka):
        raise RuntimeError("niepoprawny cursor kolejki")
    biezace_sciezki = [p.relative_to(ROOT).as_posix() for p in _moduly()]
    kolejka = [p.as_posix() for p in normalized]
    if kolejka != biezace_sciezki:
        raise RuntimeError("kolejka nie odpowiada biezacej liscie modulow")
    cursor_start = cursor
    start = time.time()
    hard = float(stan.get("blok_deadline_epoch") or 0)
    deadline = min(start + 45 * 60, hard) if hard > start else start + 45 * 60
    specs = _spec_po_key()
    zmienione = 0
    przyklady: list[str] = []

    for i in range(cursor, len(kolejka)):
        if time.time() >= deadline:
            break
        rel = kolejka[i]
        path = ROOT / rel
        tekst = path.read_text(encoding="utf-8")
        key = _key_z_pliku(path)
        spec = specs.get(key) if key else None
        if spec is None:
            raise RuntimeError(f"brak TaskSpec dla {rel} (key={key!r})")
        if spec.source_path != rel:
            raise RuntimeError(f"niezgodna sciezka TaskSpec dla {rel} (key={key!r})")
        begins, ends = tekst.count(BEGIN), tekst.count(END)
        if (begins, ends) not in ((0, 0), (1, 1)):
            raise RuntimeError(f"niejednoznaczne znaczniki TaskSpec: {rel}")
        if begins and tekst.index(BEGIN) > tekst.index(END):
            raise RuntimeError(f"odwrocone znaczniki TaskSpec: {rel}")
        if begins:
            # Dokładne znaczniki muszą być oddzielnymi komentarzami, nie
            # tekstem w literałach, komentarzami po kodzie ani ich fragmentem.
            try:
                comments = [t for t in tokenize.generate_tokens(io.StringIO(tekst).readline)
                            if t.type == tokenize.COMMENT and t.start[1] == 0
                            and t.line.rstrip("\r\n") == t.string]
            except (tokenize.TokenError, IndentationError) as exc:
                raise RuntimeError(f"nieczytelne znaczniki TaskSpec: {rel}") from exc
            if sum(t.string == BEGIN for t in comments) != 1 or sum(t.string == END for t in comments) != 1:
                raise RuntimeError(f"niepoprawne znaczniki TaskSpec: {rel}")
        nowy_blok = _blok(spec)
        if begins:
            a = tekst.index(BEGIN)
            b = tekst.index(END) + len(END)
            while b < len(tekst) and tekst[b] in "\r\n":
                b += 1
            nowy_tekst = tekst[:a] + nowy_blok + tekst[b:]
        else:
            nowy_tekst = nowy_blok + tekst
        if not dry_run:
            path.write_text(nowy_tekst, encoding="utf-8")
        zmienione += 1
        cursor = i + 1
        if len(przyklady) < 3:
            przyklady.append(rel)

    elapsed = round(time.time() - start, 1)
    wynik = {
        "timestamp": int(start),
        "blok": int(stan.get("blok", 0)),
        "dry_run": bool(dry_run),
        "cursor_start": cursor_start,
        "cursor": cursor,
        "total": len(kolejka),
        "zmienione_w_bloku": zmienione,
        "elapsed_s": elapsed,
        "deadline_epoch": int(deadline),
        "status": ("dry_run" if dry_run else
                   "zatrzymano_deadline" if cursor < len(kolejka) else "zakonczona"),
        "przykladowe_sciezki": przyklady,
    }
    if not dry_run:
        MIGRATION_STATE.write_text(
            json.dumps(wynik, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        # TYLKO pola kolejki. Nie dotykamy blok/status/deadline operatora.
        stan["kolejka"]["cursor"] = cursor
        stan["kolejka"]["task_files_zmienione"] = cursor
        stan["ostatni_wynik"] = {
            "blok": int(stan.get("blok", 0)),
            "etap": "migracja_komentarzy",
            "zmienione_w_bloku": zmienione,
            "cursor_start": cursor_start,
            "cursor": cursor,
            "total": len(kolejka),
            "elapsed_s": elapsed,
            "deadline_przekroczony": cursor < len(kolejka),
        }
        STAN.write_text(json.dumps(stan, ensure_ascii=False, indent=2) + "\n",
                        encoding="utf-8")
    print(json.dumps(wynik, ensure_ascii=False, indent=2))


def status() -> None:
    print(STAN.read_text(encoding="utf-8"))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--init", action="store_true")
    ap.add_argument("--manifest", action="store_true")
    ap.add_argument("--run-block", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--check", action="store_true", help="porównaj manifest bez zapisu")
    ap.add_argument("--notes", type=Path, help="katalog roboczy operatora (tryby historyczne)")
    args = ap.parse_args()
    # Sprawdź zanim wykona się którakolwiek akcja zapisująca.
    if args.dry_run and (args.init or args.manifest):
        ap.error("--dry-run nie może być łączone z --init ani --manifest")
    if args.check:
        if any((args.init, args.manifest, args.run_block, args.dry_run, args.status, args.notes)):
            ap.error("--check jest samodzielnym trybem bez zapisu")
        raise SystemExit(check_manifest())
    if args.init or args.run_block or args.dry_run or args.status or not args.manifest:
        notes = args.notes or os.environ.get("LOCALBENCH_NOTES")
        if not notes or not Path(notes).is_dir():
            ap.error("tryb historyczny wymaga istniejącego katalogu --notes")
        notes = Path(notes)
        STAN = notes / STAN
        KOLEJKA = notes / KOLEJKA
        MIGRATION_STATE = notes / MIGRATION_STATE
    if args.init:
        init()
    if args.manifest:
        manifest()
    if args.dry_run:
        run_block(dry_run=True)
    elif args.run_block:
        run_block(dry_run=False)
    if args.status or not any((args.init, args.manifest, args.run_block, args.dry_run)):
        status()
