"""test_0715_etap24_budzet_poziomow_50_20 — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap24_budzet_poziomow_50_20():
    """Etap 24 podwaja liczbę pytań na dwóch najwyższych poziomach: V 25→50, U 10→20."""
    from collections import Counter

    from localbench.tasks import all_tasks

    tasks = all_tasks()
    liczby = Counter(t.level for t in tasks)
    assert liczby[5] >= 50, f"poziom V ma {liczby[5]} zadań, miało być 50"
    assert liczby[6] >= 20, f"poziom U ma {liczby[6]} zadań, miało być 20"

    # zadania V/U muszą być sprawdzalne: ewaluator, scenariusz wykonania albo sędzia SQL
    for t in tasks:
        if t.level >= 5:
            sprawdzalne = (t.evaluator is not None or t.expected_stdout or t.sql_expected
                           or t.test_code)
            assert sprawdzalne, f"{t.key}: brak jakiegokolwiek mechanizmu oceny"
            assert t.solution or t.expect, f"{t.key}: brak wzorca i wyjaśnienia"

