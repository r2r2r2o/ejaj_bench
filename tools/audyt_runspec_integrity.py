#!/usr/bin/env python3
"""Sprawdza wyłącznie spójność zapisanego rdzenia RunSpec z jego spec_id.

Wynik zgodny NIE jest podpisem ani dowodem pochodzenia. Narzędzie nie zmienia
plików, resume ani rankingu; wymaga jawnej ścieżki pojedynczego RunSpec.
Komunikaty błędów odczytu nie wypisują ścieżek ani kluczy JSON, ale udany
raport nadal wypisuje nazwy pól niechronionych: nie jest redakcją sekretów.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from localbench.runspec import verify_runspec_integrity  # noqa: E402


class _DuplicateKeyError(ValueError):
    pass


def _unique_object(pairs: list[tuple[str, object]]) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise _DuplicateKeyError("duplikat klucza JSON")
        result[key] = value
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runspec", type=Path, help="jawny plik runspec-*.json")
    args = parser.parse_args()
    try:
        with args.runspec.open(encoding="utf-8") as handle:
            document = json.load(handle, object_pairs_hook=_unique_object)
    except (OSError, UnicodeError, ValueError, RecursionError) as exc:
        # Sam typ przyczyny, bez wyjątku mogącego zawierać ścieżkę lub klucz.
        if isinstance(exc, _DuplicateKeyError):
            reason = "duplikat klucza JSON"
        elif isinstance(exc, RecursionError):
            reason = "przekroczono glebokosc JSON"
        elif isinstance(exc, UnicodeError):
            reason = "niepoprawne kodowanie"
        elif isinstance(exc, OSError):
            reason = "nie mozna odczytac pliku"
        else:
            reason = "niepoprawny JSON"
        print(json.dumps({"status": "nieznany", "powod": reason}, ensure_ascii=False))
        return 2
    result = verify_runspec_integrity(document)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return {"zgodny": 0, "niezgodny": 1}.get(result["status"], 2)


if __name__ == "__main__":
    raise SystemExit(main())
