#!/usr/bin/env python3
"""Opt-in diagnostyka Monte Carlo ogólnego CI; nie jest dowodem poprawności CI."""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from localbench.v3.bootstrap_stability_audit import audit_bootstrap_stability  # noqa: E402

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
    parser.add_argument("model_a", help="pierwszy model, jawnie wskazany")
    parser.add_argument("model_b", help="drugi model, jawnie wskazany")
    parser.add_argument("--seedy", type=int, default=8, help="liczba ustalonych seedów, 2..20")
    parser.add_argument("--repliki", type=int, default=1200, help="repliki na seed, 100..4000")
    args = parser.parse_args()
    try:
        with args.plik.open("rb") as fh:
            data = fh.read(_LIMIT + 1)
        if len(data) > _LIMIT:
            raise ValueError("limit")
        document = json.loads(data.decode("utf-8"), object_pairs_hook=_unique,
                              parse_constant=_constant, parse_float=_finite)
        result = audit_bootstrap_stability(document, args.model_a, args.model_b,
                                           n_seeds=args.seedy, reps=args.repliki)
    except (OSError, UnicodeError, ValueError, RecursionError):
        result = {"status": "niepelne_dane", "powod": "niepoprawny_plik"}
    print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    return 0 if result["status"] == "ograniczony" else 2


if __name__ == "__main__":
    raise SystemExit(main())
