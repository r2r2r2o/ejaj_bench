#!/usr/bin/env python3
"""Sprawdź trzy deklaracje samooceny z rekordami; bez sprawdzania pochodzenia."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from localbench.v3.self_grade_summary_audit import audit_self_grade_summary  # noqa: E402
from tools.audyt_para_runspec import _load  # noqa: E402


class _SafeParser(argparse.ArgumentParser):
    def error(self, _message: str) -> None:
        print(json.dumps({'status':'nieznany','powod':'niepoprawne argumenty'},ensure_ascii=False))
        self.exit(2)


def main() -> int:
    parser = _SafeParser(description=__doc__)
    parser.add_argument('wynik', type=Path, help='jawny plik wynikowy JSON')
    args = parser.parse_args()
    try:
        result = audit_self_grade_summary(_load(args.wynik))
    except (OSError, UnicodeError, ValueError, TypeError, OverflowError, RecursionError):
        result = {'status':'nieznany','powod':'plik nieczytelny lub niepoprawny'}
    print(json.dumps(result,ensure_ascii=False,allow_nan=False,indent=2))
    return {'brak_wykrytych_ostrzezen':0,'ostrzezenia':1}.get(result['status'],2)


if __name__ == '__main__':
    raise SystemExit(main())
