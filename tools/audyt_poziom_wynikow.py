#!/usr/bin/env python3
"""Licznik nietypowych poziomów w jednym jawnym JSON, bez zmian danych.

Wynik zawiera tylko agregaty, nie wypisuje nazw, ścieżek, kluczy ani odpowiedzi.
Nie dowodzi poprawności poziomów względem planu, autentyczności lub jakości.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from localbench.v3.level_audit import audit_level_quality  # noqa: E402

MAX_BYTES = 20 * 1024 * 1024


def _unique(pairs: list[tuple[str, object]]) -> dict:
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError("duplikat klucza JSON")
        out[key] = value
    return out


class _SafeParser(argparse.ArgumentParser):
    def error(self, _message: str) -> None:
        print(json.dumps({"status": "nieznany", "powod": "niepoprawne argumenty"}, ensure_ascii=False))
        self.exit(2)


def main() -> int:
    parser = _SafeParser(description=__doc__)
    parser.add_argument("plik", type=Path, help="jawny plik wynikowy JSON")
    args = parser.parse_args()
    constants = 0

    def record_constant(value: str) -> float:
        nonlocal constants
        constants += 1
        return {"NaN": float("nan"), "Infinity": float("inf"), "-Infinity": -float("inf")}[value]

    try:
        if not args.plik.is_file():
            raise ValueError("nie jest plikiem")
        with args.plik.open("rb") as handle:
            raw = handle.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError("przekroczono limit")
        document = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique,
                              parse_constant=record_constant)
        result = audit_level_quality(document)
    except (OSError, UnicodeError, ValueError, TypeError, OverflowError, RecursionError):
        print(json.dumps({"status": "nieznany", "powod": "plik nieczytelny lub niepoprawny"},
                         ensure_ascii=False))
        return 2
    result["niestandardowe_stale_json"] = constants
    if constants:
        result["status"] = "ostrzezenia"
    print(json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2))
    return {"brak_wykrytych_ostrzezen": 0, "ostrzezenia": 1}.get(result["status"], 2)


if __name__ == "__main__":
    raise SystemExit(main())
