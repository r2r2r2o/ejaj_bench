"""test_0702_effective_score_keeps_partial_credit — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_effective_score_keeps_partial_credit():
    """Wynik surowy, także poniżej progu, liczy się proporcjonalnie."""
    from localbench.quality import effective_score

    for score in (0.0, 0.01, 0.2, 0.5, 0.6, 0.66, 2 / 3, 0.67, 0.75, 1.0):
        assert effective_score(score) == score
        assert effective_score(score, 6) == 2 * score
    assert effective_score("0.5", "6") == 1.0
    for score in (None, "błędny", float("nan"), float("-inf"), -0.5):
        assert effective_score(score, 6) == 0.0

