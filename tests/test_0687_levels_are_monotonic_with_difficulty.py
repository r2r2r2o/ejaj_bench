"""test_0687_levels_are_monotonic_with_difficulty — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import TASKS
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_levels_are_monotonic_with_difficulty():
    """Poziom literowy nie może przeczyć pierwotnej trudności: d1→B, d3→M/H, d5→U."""
    from localbench.tasks import TASKS

    for t in TASKS:
        if t.difficulty == 1:
            assert t.level == 1, t.key
        elif t.difficulty == 2:
            assert t.level == 2, t.key
        elif t.difficulty == 3:
            assert t.level in (3, 4), t.key
        elif t.difficulty == 4:
            assert t.level == 5, t.key
        else:
            assert t.level == 6, t.key

