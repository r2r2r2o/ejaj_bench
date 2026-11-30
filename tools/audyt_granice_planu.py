#!/usr/bin/env python3
"""Ręczny audyt granic różnicy A minus B (w pp); wynik nie jest CI ani rankingiem.

Wejście JSON: {"plan":[{"key":"...","level":1}],
              "a":[{"key":"...","level":1,"score":0.5}], "b":[]}.
Rekord error=true zamiast score oznacza brak wyniku. Nie skanuje katalogów,
nie wyprowadza planu z rejestru i nie sprawdza jego pochodzenia. Import funkcji
wagi ładuje moduł tasks, ale nie uruchamia evaluatorów. Niczego nie zapisuje.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from localbench.v3.complete_plan_audit import declared_plan_bounds  # noqa: E402

MAX_BYTES = 20 * 1024 * 1024


def _unique(pairs: list[tuple[str, object]]) -> dict:
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError("duplikat klucza JSON")
        out[key] = value
    return out


def _invalid_constant(_value: str) -> None:
    raise ValueError("niefinitywna liczba JSON")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="jawny plik JSON z planem i dwiema listami wynikow")
    args = parser.parse_args()
    try:
        if not args.input.is_file():
            raise ValueError("plik nie istnieje lub nie jest zwyklym plikiem")
        with args.input.open("rb") as handle:
            raw = handle.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError("przekroczono limit rozmiaru")
        document = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique,
                              parse_constant=_invalid_constant)
        result = declared_plan_bounds(document)
    except (OSError, UnicodeError, ValueError, TypeError, OverflowError, RecursionError):
        # Nie wypisujemy nazw kluczy, ścieżek ani treści wejścia (mogą być wrażliwe).
        print(json.dumps({"status": "nieznany", "powod": "plik nieczytelny lub niepoprawny"},
                         ensure_ascii=False))
        return 2
    print(json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
