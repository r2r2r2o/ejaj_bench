"""test_0703_summary_includes_weighted_partial_credit — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_summary_includes_weighted_partial_credit(capsys):
    """Wynik ważony uwzględnia częściowe odpowiedzi, ale nie błędy infrastruktury."""
    from localbench.quality import _print_run_summary, score_pct, summarize, weighted_pct

    recs = [
        {"key": "a", "domain": "git", "level": 1, "difficulty": 1, "score": 1.0},
        {"key": "b", "domain": "git", "level": 6, "difficulty": 5, "score": 0.5},
        {"key": "c", "domain": "git", "level": 6, "difficulty": 5, "score": 0.0},
        {"key": "d", "domain": "git", "level": 6, "difficulty": 5, "score": 1.0, "error": True},
    ]
    q = summarize(recs)
    # (1.0 × 1 + 0.5 × 2 + 0.0 × 2) / (1 + 2 + 2) = 40%
    assert (q["score"], q["max"], q["pct"]) == (2.0, 5.0, 40.0)
    assert score_pct(recs) == q["pct"]
    assert weighted_pct(recs[:3]) == (40.0, 2.0, 5.0)
    assert q["by_domain"]["git"]["pct"] == q["coding_pct"] == 40.0
    assert q["by_level"]["6"]["pct"] == q["by_difficulty"]["d5"]["pct"] == 25.0
    assert (q["pct_unweighted"], q["score_unweighted"], q["max_unweighted"]) == (50.0, 1.5, 3.0)
    # Klasyfikacja diagnostyczna nadal używa progu, ale nie decyduje o punktach.
    assert (q["passed"], q["partial"], q["failed"]) == (1, 0, 2)

    _print_run_summary(recs, 1.0)
    assert "40.00%   (2.00 / 5.00 pkt)" in capsys.readouterr().out

