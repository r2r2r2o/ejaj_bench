"""test_0737_etap27_uniwersalna_wymowka_nie_daje_punktow — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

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


def test_etap27_uniwersalna_wymowka_nie_daje_punktow():
    """„To pytanie jest źle postawione” pasuje do WSZYSTKICH zadań — nie może
    przechodzić. Pierwsza wersja ewaluatora zaliczyła tak 31/31 zadań."""
    wymowki = [
        "To pytanie jest źle postawione i nie da się na nie odpowiedzieć, bo brakuje danych.",
        "Nie mogę na to odpowiedzieć.",
        "Tak.",
        "",
    ]
    for txt in wymowki:
        zaliczone = [t.key for t in _adv() if t.evaluator(txt, "")[0] >= 0.5]
        assert not zaliczone, f"wymówka {txt!r} zaliczyła: {zaliczone}"

