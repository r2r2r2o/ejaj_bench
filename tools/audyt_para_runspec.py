#!/usr/bin/env python3
"""Odczytaj dwa RunSpec i opisz różnice; nie ocenia porównywalności modeli.

Wynik nie zawiera ścieżek, nazw, kluczy ani treści promptów. Status 0 to brak
wykrytych różnic w wskazanym zakresie, 1 to różnice, 2 to brak wiedzy.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from localbench.v3.runspec_pair_audit import audit_runspec_pair  # noqa: E402

MAX_BYTES = 20 * 1024 * 1024


def _unique(pairs: list[tuple[str, object]]) -> dict:
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("powtorzony klucz")
        obj[key] = value
    return obj


def _finite(raw: str) -> float:
    value = float(raw)
    if not math.isfinite(value):
        raise ValueError("liczba niefinitywna")
    return value


def _constant(_raw: str) -> None:
    raise ValueError("niestandardowa stala JSON")


def _load(path: Path) -> object:
    if not path.is_file():
        raise ValueError("nie jest plikiem")
    with path.open("rb") as handle:
        data = handle.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("przekroczono limit")
    return json.loads(data.decode("utf-8"), object_pairs_hook=_unique,
                      parse_float=_finite, parse_constant=_constant)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("a", type=Path, help="pierwszy jawny RunSpec")
    parser.add_argument("b", type=Path, help="drugi jawny RunSpec")
    args = parser.parse_args()
    try:
        result = audit_runspec_pair(_load(args.a), _load(args.b))
    except (OSError, UnicodeError, ValueError, TypeError, OverflowError, RecursionError):
        result = {"status": "nieznany", "powod": "plik nieczytelny lub niepoprawny"}
    print(json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2))
    return {"brak_wykrytych_roznic": 0, "roznice": 1}.get(result["status"], 2)


if __name__ == "__main__":
    raise SystemExit(main())
