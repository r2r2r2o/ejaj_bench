#!/usr/bin/env python3
"""Porównaj wybrane deklaracje wyniku z RunSpec; nie dowodzi pochodzenia.

Wynik to tylko agregaty; pliki i ranking nie są modyfikowane.
"""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from localbench.v3.runspec_result_audit import audit_runspec_result  # noqa: E402
from tools.audyt_para_runspec import _load  # noqa: E402


class _SafeParser(argparse.ArgumentParser):
    def error(self, _message: str) -> None:
        print(json.dumps({"status": "nieznany", "powod": "niepoprawne argumenty"}, ensure_ascii=False))
        self.exit(2)


def main() -> int:
    parser = _SafeParser(description=__doc__)
    parser.add_argument("runspec", type=Path, help="jawny plik RunSpec")
    parser.add_argument("wynik", type=Path, help="jawny plik wynikowy")
    parser.add_argument("--model-index", type=int, default=None,
                        help="indeks modelu od zera; wymagany dla wielu modeli")
    args = parser.parse_args()
    try:
        result = audit_runspec_result(_load(args.runspec), _load(args.wynik), model_index=args.model_index)
    except (OSError, UnicodeError, ValueError, TypeError, OverflowError, RecursionError):
        result = {"status": "nieznany", "powod": "plik nieczytelny lub niepoprawny"}
    print(json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2))
    return {"zgodne_deklaracje": 0, "roznice": 1}.get(result["status"], 2)


if __name__ == "__main__":
    raise SystemExit(main())
