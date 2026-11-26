"""test_0692_summarize_exposes_levels_and_token_totals — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_summarize_exposes_levels_and_token_totals():
    from localbench.quality import summarize

    recs = [
        {"key": "a", "domain": "logika", "difficulty": 3, "level": 3, "score": 1.0,
         "decode_tps": 12.0, "wall_s": 1.0, "tokens_in": 100, "tokens_out": 50},
        {"key": "b", "domain": "logika", "difficulty": 5, "level": 6, "score": 0.0,
         "decode_tps": 8.0, "wall_s": 2.0, "tokens_in": 40, "tokens_out": 10},
    ]
    s = summarize(recs)
    assert s["by_level"]["3"]["letter"] == "M"
    assert s["by_level"]["6"]["letter"] == "U"
    assert s["tokens_in_total"] == 140
    assert s["tokens_out_total"] == 60
    assert s["passed"] == 1 and s["failed"] == 1

