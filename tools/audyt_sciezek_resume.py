#!/usr/bin/env python3
"""Opcjonalna ograniczona kontrola aliasów plików; nie uruchamia resume."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from localbench.v3.resume_path_audit import audit_resume_paths  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    # Zachowaj surową pisownię: Path usuwa m.in. końcowe / i /.,
    # które mogą odmiennie zachowywać się przy otwarciu pliku.
    parser.add_argument("--baza", required=True)
    parser.add_argument("--latka", action="append", default=[])
    parser.add_argument("--wynik", required=True)
    parser.add_argument("--raport")
    args = parser.parse_args()
    result = audit_resume_paths([args.baza, *args.latka], args.wynik, args.raport)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return {"ograniczony": 0, "sygnaly": 1, "niepelne_dane": 2}[result["status"]]


if __name__ == "__main__":
    raise SystemExit(main())
