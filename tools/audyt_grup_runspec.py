#!/usr/bin/env python3
"""Porównaj deklaracje grup RunSpec z rejestrem tego procesu; nie czyta wyników."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from localbench.v3.runspec_group_audit import audit_runspec_groups  # noqa: E402
from tools.audyt_para_runspec import _load  # noqa: E402


class _SafeParser(argparse.ArgumentParser):
    def error(self, _message: str) -> None:
        print(json.dumps({"status": "nieznany", "powod": "niepoprawne argumenty"}, ensure_ascii=False))
        self.exit(2)


def main() -> int:
    parser = _SafeParser(description=__doc__)
    parser.add_argument("runspec", type=Path, help="jawny plik RunSpec")
    args = parser.parse_args()
    try:
        result = audit_runspec_groups(_load(args.runspec))
    except (OSError, UnicodeError, ValueError, TypeError, OverflowError, RecursionError):
        result = {"status": "nieznany", "powod": "plik nieczytelny lub niepoprawny"}
    print(json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2))
    return {"zgodne_deklaracje": 0, "roznice": 1}.get(result["status"], 2)


if __name__ == "__main__":
    raise SystemExit(main())
