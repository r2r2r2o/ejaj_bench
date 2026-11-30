#!/usr/bin/env python3
"""Opt-in kontrola spójności samooceny per poziom, nie poprawności pomiaru."""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from localbench.v3.self_grade_levels_audit import audit_self_grade_levels  # noqa: E402

_LIMIT = 20 * 1024 * 1024


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate")
        result[key] = value
    return result


def _constant(_value):
    raise ValueError("nonfinite")


def _finite(value):
    number = float(value)
    if not math.isfinite(number):
        raise ValueError("nonfinite")
    return number


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plik", type=Path, help="plik wyników JSON do 20 MiB")
    args = parser.parse_args()
    try:
        with args.plik.open("rb") as fh:
            data = fh.read(_LIMIT + 1)
        if len(data) > _LIMIT:
            raise ValueError("limit")
        document = json.loads(data.decode("utf-8"), object_pairs_hook=_unique,
                              parse_constant=_constant, parse_float=_finite)
        result = audit_self_grade_levels(document)
    except (OSError, UnicodeError, ValueError, RecursionError):
        result = {"status": "niepelne_dane", "powod": "niepoprawny_plik_lub_limit"}
    print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    return {"ograniczony": 0, "sygnaly": 1}.get(result["status"], 2)


if __name__ == "__main__":
    raise SystemExit(main())
