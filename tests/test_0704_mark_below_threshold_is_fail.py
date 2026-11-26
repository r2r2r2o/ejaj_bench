"""test_0704_mark_below_threshold_is_fail — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_mark_below_threshold_is_fail():
    """Klasyfikacja wyniku poniżej progu nie zależy od jego wyglądu w logu."""
    from localbench.quality import _mark

    for score in (0.0, 0.2, 0.33, 0.49, 0.5, 0.6, 0.66):
        assert _mark({"score": score}) == "-", f"{score} powinno być porażką"
    assert _mark({"score": 0.67}) == "±"
    assert _mark({"score": 0.99}) == "±"
    assert _mark({"score": 1.0}) == "+"

