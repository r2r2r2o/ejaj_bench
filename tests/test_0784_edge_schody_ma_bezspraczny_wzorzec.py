"""test_0784_edge_schody_ma_bezspraczny_wzorzec — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_edge_schody_ma_bezspraczny_wzorzec():
    """Wzorzec zadania nie może przeczyć sam sobie.

    `edge-schody` zaczynał się od „3 kondygnacje”, w środku mówił „więc
    wchodzisz 4”, a ewaluator wymaga JEDNEJ liczby przy etykiecie — własne
    `solution` zadania dostawało 0.7 zamiast 1.0.
    """
    from localbench.tasks import get_tasks

    zadanie = next(t for t in get_tasks() if t.key == "edge-schody")
    assert zadanie.evaluator(zadanie.solution)[0] == 1.0
    assert zadanie.evaluator(zadanie.expect)[0] == 1.0

