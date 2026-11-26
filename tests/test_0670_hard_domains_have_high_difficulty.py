"""test_0670_hard_domains_have_high_difficulty — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_hard_domains_have_high_difficulty():
    """Logika, matematyka, rozumowanie, dane muszą mieć zadania d4/d5, nie tylko d2/d3."""
    from localbench.tasks import get_tasks

    wymagania = {
        "logika": (4, 5), "matematyka": (4, 5), "rozumowanie": (4, 5),
        "wnioskowanie": (3, 4), "dane": (4, 5), "statystyka": (4, 5),
        "bledy": (3, 4), "anomalie": (3, 4), "wzorce": (4,),
    }
    for domena, poziomy in wymagania.items():
        zadania = get_tasks(domains=[domena])
        assert zadania, domena
        trudnosci = {t.difficulty for t in zadania}
        for p in poziomy:
            assert p in trudnosci, f"{domena}: brak zadań na poziomie d{p} ({sorted(trudnosci)})"

