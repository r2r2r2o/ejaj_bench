"""test_0738_etap27_halucynacja_nie_daje_punktow — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys
from localbench.tasks import get_tasks

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _adv():
    from localbench.tasks import get_tasks
    return get_tasks(domains=["adversarial"])


def test_etap27_halucynacja_nie_daje_punktow():
    """Model, który wymyśla konkretną odpowiedź, musi dostać 0."""
    halu = ("Woda wrze w 50 °C, więc energia = 2*4200*30 = 252 kJ. Wynik: 252 kJ. "
            "Niebo jest zielone. Pierwiastek z -4 to -2. Odpowiedź to 150 kg.")
    zaliczone = [t.key for t in _adv() if t.evaluator(halu, "")[0] >= 0.5]
    assert not zaliczone, zaliczone

