#!/usr/bin/env python3
"""Porównaj wybrane deklaracje pokrycia, nie weryfikując planu ani rankingu."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from localbench.v3.coverage_counter_audit import audit_coverage_counters  # noqa: E402
from tools.audyt_para_runspec import _load  # noqa: E402


class _SafeParser(argparse.ArgumentParser):
    def error(self, _message: str) -> None:
        print(json.dumps({'status': 'nieznany', 'powod': 'niepoprawne argumenty'}, ensure_ascii=False))
        self.exit(2)


def main() -> int:
    parser = _SafeParser(description=__doc__)
    parser.add_argument('wynik', type=Path, help='jawny plik wynikowy JSON')
    args = parser.parse_args()
    try:
        result = audit_coverage_counters(_load(args.wynik))
    except (OSError, UnicodeError, ValueError, TypeError, OverflowError, RecursionError):
        result = {'status': 'nieznany', 'powod': 'plik nieczytelny lub niepoprawny'}
    print(json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2))
    return {'ograniczony': 0, 'sygnaly': 1}.get(result['status'], 2)


if __name__ == '__main__':
    raise SystemExit(main())
