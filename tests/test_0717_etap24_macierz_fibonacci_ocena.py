"""test_0717_etap24_macierz_fibonacci_ocena — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap24_macierz_fibonacci_ocena():
    """Nowe V: A^100 — poprawna odpowiedź punktuje, F(100) (klasyczna pomyłka) nie."""
    from localbench.tasks import all_tasks

    t = {x.key: x for x in all_tasks()}["v-top-macierz-fibonacci"]
    assert t.level == 5
    assert t.evaluator(t.solution, "")[0] == 1.0
    assert t.evaluator("573 147 844 013 817 084 101", "")[0] == 1.0   # separatory tysięcy
    assert t.evaluator("354224848179261915075", "")[0] == 0.0        # F(100), nie F(101)

