"""test_0691_summary_reports_tokens_and_performance — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_summary_reports_tokens_and_performance(capsys):
    """Podsumowanie musi podać tok/s, tokeny wej/wyj, czas i rozbicie na dziedziny/poziomy."""
    from localbench.quality import _print_run_summary

    records = [
        {"key": "a", "domain": "logika", "level": 4, "score": 1.0, "decode_tps": 20.0,
         "tokens_in": 500, "tokens_out": 200, "wall_s": 10.0, "ttft_s": 0.5},
        {"key": "b", "domain": "matematyka", "level": 6, "score": 0.0, "decode_tps": 10.0,
         "tokens_in": 400, "tokens_out": 100, "wall_s": 10.0, "ttft_s": 0.5},
    ]
    _print_run_summary(records, 20.0)
    out = capsys.readouterr().out

    assert "tok/s" in out
    assert "900" in out and "300" in out          # sumy tokenów wej/wyj
    assert "50.00%" in out                         # ocena łączna (1.0/2)
    assert "Dziedziny" in out and "logika" in out
    assert "Poziomy trudności" in out and "ultra hard" in out
    assert "czas łączny" in out

