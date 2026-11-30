#!/usr/bin/env python3
"""Opcjonalny podgląd kolizji rekordów jednego modelu; nie uruchamia resume."""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from localbench.v3.resume_collision_audit import audit_resume_collisions  # noqa: E402

_LIMIT = 20 * 1024 * 1024  # wspólnie dla wszystkich plików


def _unique(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError("duplicate")
        out[key] = value
    return out


def _constant(_value):
    raise ValueError("nonfinite")


def _finite(value):
    number = float(value)
    if not math.isfinite(number):
        raise ValueError("nonfinite")
    return number


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pliki", type=Path, nargs="+", help="baza i 1–8 łatek; razem do 20 MiB")
    args = parser.parse_args()
    try:
        if not 2 <= len(args.pliki) <= 9:
            result = {"status": "niepelne_dane", "powod": "liczba_plikow"}
        else:
            documents = []
            remaining = _LIMIT
            for path in args.pliki:
                with path.open("rb") as fh:
                    raw = fh.read(remaining + 1)
                if len(raw) > remaining:
                    raise ValueError("limit")
                remaining -= len(raw)
                documents.append(json.loads(raw.decode("utf-8"), object_pairs_hook=_unique,
                                            parse_constant=_constant, parse_float=_finite))
            result = audit_resume_collisions(documents)
    except (OSError, UnicodeError, ValueError, RecursionError):
        result = {"status": "niepelne_dane", "powod": "niepoprawny_plik_lub_limit"}
    print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    return 0 if result["status"] == "ograniczony" else 2


if __name__ == "__main__":
    raise SystemExit(main())
