#!/usr/bin/env python3
"""Offline: zlicz pozycje ról w jednym jawnym pliku wyników bench JSON.

Nie wywołuje modeli ani nie zapisuje danych; nie wypisuje nazw, ścieżek,
kluczy tasków, treści odpowiedzi, ocen czy wyjątków. Wskazanie pojedynczego
pliku jest obowiązkowe, bez przeszukiwania katalogów. Nie testuje biasu ani
pochodzenia zapisów i nie wpływa na ranking.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from localbench.v3.order_audit import audit_order  # noqa: E402

MAX_BYTES = 20 * 1024 * 1024
_NOTE = "Brak danych lub bledny plik nie dowodzi rownowagi, jakosci ani kalibracji."


def _unique(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError("duplikat")
        out[key] = value
    return out


def _constant(_value):
    raise ValueError("niefinitywny JSON")


def _finite_float(value):
    v = float(value)
    if not math.isfinite(v):
        raise ValueError("niefinitywny JSON")
    return v


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plik", type=Path, help="jawny plik bench JSON")
    args = parser.parse_args()
    try:
        if not args.plik.is_file():
            raise ValueError("plik")
        with args.plik.open("rb") as handle:
            raw = handle.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError("limit")
        doc = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique,
                         parse_constant=_constant, parse_float=_finite_float)
        models = doc.get("models") if isinstance(doc, dict) else None
        if not isinstance(models, list) or not models:
            raise ValueError("modele")
        reports = []
        for i, model in enumerate(models, 1):
            quality = model.get("quality") if isinstance(model, dict) else None
            rows = quality.get("tasks") if isinstance(quality, dict) else None
            result = audit_order(rows)
            reports.append({"numer_modelu_w_pliku": i, **result})
        status = "ograniczony" if all(x["status"] == "ograniczony" for x in reports) else "niepelny"
        output = {"status": status, "modele": reports}
    except (OSError, UnicodeError, ValueError, TypeError, OverflowError, RecursionError):
        output = {"status": "nieznany", "zastrzezenie": _NOTE}
    print(json.dumps(output, ensure_ascii=False, allow_nan=False, indent=2))
    return {"ograniczony": 0, "niepelny": 1}.get(output["status"], 2)


if __name__ == "__main__":
    raise SystemExit(main())
