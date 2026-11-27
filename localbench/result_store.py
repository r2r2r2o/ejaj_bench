"""Warstwa PERSISTENCE wyników (#87, P2 z oceny zewnętrznej).

Ocena: „quality.py combines grading dispatch, scheduling, persistence,
summaries and progress output" i „gradually extract scheduling/storage/
presentation ... while preserving working behavior".

To jest PIERWSZY, najmniej inwazyjny krok: wyodrębniam wyłącznie **zapis**.
`quality._zapisz_checkpoint` i `runspec.save_runspec` zostają jako aliasy na
te same funkcje, więc istniejące wywołania, testy i `resume` widzą identyczne
API i identyczny kształt pliku. Nie zmieniamy ani jednej wartości w JSON-ie.

Wszystkie zapisy są ATOMOWE (`plik.tmp` + `os.replace`) i POŁYKUJĄ `OSError`:
checkpoint jest wygodą, nie może zamienić udanego przebiegu w porażkę, a
`resume` czytający urwany JSON byłby gorszy niż brak pliku (wada #67).
"""
from __future__ import annotations

import json
import os
from typing import Any


def zapisz_json_atomowo(dane: Any, path: str) -> bool:
    """Zapisuje `dane` jako JSON, atomowo. Zwraca False przy błędzie I/O.

    Używana przez checkpoint ORAZ pełny RunSpec — wcześniej oba miejsca
    miały własną kopię tego samego `try/except OSError` (i oba musiały
    pamiętać o `os.makedirs` oraz sprzątaniu `.tmp`).
    """
    tmp = f"{path}.tmp"
    try:
        os.makedirs(os.path.dirname(os.path.abspath(path)) or ".", exist_ok=True)
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(dane, fh, ensure_ascii=False, indent=1, default=str)
        os.replace(tmp, path)
        return True
    except OSError:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        return False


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
    dane = {
        "format": 1,
        "schema_version": SCHEMA_VERSION,
        "states_schema": list(STANY),
        "model": model_name,
        "total": total,
        "zapisano": len(records),
        "model_errors": model_errors,
        "infra_skips": infra_skips,
        "partial_abort": partial_abort,
        "tasks": [{k: v for k, v in r.items() if k != "_pozycja"} for r in records],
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
