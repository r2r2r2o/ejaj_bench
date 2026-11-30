#!/usr/bin/env python3
"""Opt-in diagnostyka deklaracji surowego checkpointu, tylko do odczytu.

Wynik nie ujawnia nazw, kluczy ani zawartości; nie redaguje oryginalnych plików
lub innych logów. Nie dowodzi wykonania, aktualności ani bezpieczeństwa danych.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from localbench.v3.checkpoint_audit import audit_checkpoint  # noqa: E402

_LIMIT = 20 * 1024 * 1024


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate")
        result[key] = value
    return result


def _no_constants(_value):
    raise ValueError("nonfinite")


def _finite_float(value):
    number = float(value)
    if not math.isfinite(number):
        raise ValueError("nonfinite")
    return number


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plik", type=Path, help="jawny surowy checkpoint JSON do 20 MiB")
    args = parser.parse_args()
    try:
        with args.plik.open("rb") as fh:
            data = fh.read(_LIMIT + 1)
        if len(data) > _LIMIT:
            raise ValueError("limit")
        doc = json.loads(data.decode("utf-8"), object_pairs_hook=_unique,
                         parse_constant=_no_constants, parse_float=_finite_float)
        result = audit_checkpoint(doc)
    except (OSError, UnicodeError, ValueError, RecursionError):
        result = {"status": "nieznany", "powod": "nie mozna odczytac poprawnego JSON w limicie"}
    print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    return {"ograniczony": 0, "sygnaly": 1}.get(result["status"], 2)


if __name__ == "__main__":
    raise SystemExit(main())
