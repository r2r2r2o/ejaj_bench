"""Warstwa PERSISTENCE wyników (#87, P2 z oceny zewnętrznej).

Ocena: „quality.py combines grading dispatch, scheduling, persistence,
summaries and progress output" i „gradually extract scheduling/storage/
presentation ... while preserving working behavior".

Warstwa obejmuje zapis checkpointów i RunSpec. `quality._zapisz_checkpoint`
jest aliasem `zapisz_checkpoint`; `runspec.save_runspec` przed wywołaniem
writera dodatkowo materializuje i sprawdza migawkę rdzenia. Kształt JSON dla
poprawnych danych pozostaje bez zmian.

Zapisy używają własnego pliku tymczasowego w tym samym katalogu i `os.replace`;
`OSError` daje False. Zależnie od systemu plików replace ogranicza ryzyko
odczytu częściowego pliku; nie gwarantuje fsync, kolejności zwycięskich zapisów
ani tego, że inny proces nie nadpisze później wyniku.
"""
from __future__ import annotations

import json
import os
import uuid
from typing import Any


def zapisz_json_atomowo(dane: Any, path: str) -> bool:
    """JSON przez osobny plik w tym samym katalogu i `os.replace`.

    False oznacza błąd I/O; inne wyjątki propagują. Równoczesne zapisy nie
    współdzielą pliku tymczasowego, ale ostatni replace wygrywa i sukces nie
    gwarantuje trwałości, autentyczności ani późniejszego stanu ścieżki.
    Nowy plik jest tworzony z trybem 0666 podlegającym umask i regułom systemu;
    replace nie zachowuje uprawnień poprzedniego pliku docelowego.
    """
    tmp = None
    fd = None
    try:
        katalog = os.path.dirname(os.path.abspath(path)) or "."
        os.makedirs(katalog, exist_ok=True)
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_BINARY", 0)
        for _ in range(10):
            candidate = os.path.join(katalog, f".localbench-{uuid.uuid4().hex}.tmp")
            try:
                fd = os.open(candidate, flags, 0o666)
                tmp = candidate
                break
            except FileExistsError:
                continue
        else:
            raise FileExistsError("nie udalo sie utworzyc pliku tymczasowego")
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fd = None
            json.dump(dane, fh, ensure_ascii=False, indent=1, default=str)
        os.replace(tmp, path)
        tmp = None
        return True
    except OSError:
        return False
    finally:
        if fd is not None:
            try:
                os.close(fd)
            except OSError:
                pass
        if tmp is not None:
            try:
                os.unlink(tmp)
            except OSError:
                pass


def wczytaj_json(path: str) -> Any | None:
    """Czyta plik wynikowy. Uszkodzony/brakujący → None, bez wyjątku."""
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def zapisz_checkpoint(path: str, records: list[dict], total: int,
                      model_name: str, model_errors: int, infra_skips: int,
                      partial_abort: str, *, spec=None, states: dict | None = None,
                      runspec_path: str | None = None,
                      sandbox_status: dict | None = None) -> bool:
    """Zapisuje dotychczasowe wyniki warstwy jakości po KAŻDYM zadaniu (#67).

    Przebieg na Windows przerwał się na zadaniu 23 z 1786 i plik wynikowy
    zawierał `"quality": {}` — 22 ocenione odpowiedzi przepadły, bo zapis
    następował dopiero po całej warstwie.

    #86: checkpoint niesie `schema_version`, `run_spec_id`, komplet
    `planned_keys` i jawne `states`, żeby `resume` nie mogło pomieszać
    różnych przebiegów ani zgubić zadań, których jeszcze nie wysłano.
    """
    from .runspec import SCHEMA_VERSION, STANY
    from .v3.config import v3_status
    from .scoring import self_grade_mean_pct, self_grade_numeric_count, self_grade_weighted_pct
    dane = {
        "format": 1,
        "schema_version": SCHEMA_VERSION,
        "states_schema": list(STANY),
        "model": model_name,
        "total": total,
        "zapisano": len(records),
        "model_errors": model_errors,
        "infra_skips": infra_skips,
        "grader_errors": sum(r.get("grade_status") == "grader_error" for r in records),
        "partial_abort": partial_abort,
        "tasks": [{k: v for k, v in r.items() if k != "_pozycja"} for r in records],
        # v3: checkpoint niesie OSOBNĄ samoocenę i jej wagę 0 w rankingu.
        "v3": v3_status(),
        "self_grade": {
            "mean_pct": self_grade_mean_pct(records),
            "weighted_pct": self_grade_weighted_pct(records),
            "numeric_count": self_grade_numeric_count(records),
            "weight_in_ranking": 0.0,
            "per_task_field": "self_grade_pct",
            "cumulative_field": "self_grade_cumulative_pct",
        },
    }
    # (#10) Checkpoint też jest wynikiem/raportem: niesie jawny status
    # piaskownicy, żeby `resume` mógł rozpoznać łatkę z innej maszyny.
    if sandbox_status is not None:
        dane["sandbox_status"] = sandbox_status
    if spec is not None:
        dane.update({
            "run_spec_id": spec.spec_id,
            "runspec_path": runspec_path,
            "planned_keys": list(spec.planned_keys),
            "states": dict(states or {}),
        })
    return zapisz_json_atomowo(dane, path)


def zapisz_runspec(spec_dict: dict, path: str) -> bool:
    """Pełny, ~1,5 MB RunSpec — zapisywany RAZ na przebieg, nie po zadaniu."""
    return zapisz_json_atomowo(spec_dict, path)


def sciezka_runspec(checkpoint_path: str, spec_id: str) -> str:
    """`runspec-<12 znaków hash>.json` obok checkpointu."""
    katalog = os.path.dirname(os.path.abspath(checkpoint_path))
    return os.path.join(katalog, f"runspec-{spec_id[:12]}.json")


def sciezka_runspec_w_katalogu(outdir: str, spec_id: str) -> str:
    """(#89) `runspec-<12 znaków>.json` w KATALOGU WYNIKÓW, bez checkpointu.

    Do #89 pełny RunSpec powstawał wyłącznie jako sąsiad pliku checkpointu
    (`checkpoint_path`). Kto wywołał `run_quality()` bez checkpointu — lub
    wyłączył go — dostawał w wyniku tylko `spec_id` i `run_spec_ref`, a
    dokładne prompty/limity znikały bez śladu. To ta sama nazwa co przy
    checkpointcie, więc `resume` i raporty czytają oba warianty identycznie.
    """
    return os.path.join(os.path.abspath(outdir), f"runspec-{spec_id[:12]}.json")
