"""test_0670_hard_domains_have_high_level — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Dawniej sprawdzał autorską skalę 1–5; po konsolidacji sprawdza jedyną
skalę `level` 5–6 (V/U).
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_hard_domains_have_high_level():
    """Logika, matematyka, rozumowanie, dane muszą mieć zadania V/U, nie tylko B/E."""
    from localbench.tasks import get_tasks

    wymagania = {
        "logika": (5, 6), "matematyka": (5, 6), "rozumowanie": (5, 6),
        "wnioskowanie": (4, 5), "dane": (5, 6), "statystyka": (5, 6),
        "bledy": (4, 5), "anomalie": (4, 5), "wzorce": (5,),
    }
    for domena, poziomy in wymagania.items():
        zadania = get_tasks(domains=[domena])
        assert zadania, domena
        poziomy_obecne = {t.level for t in zadania}
        for p in poziomy:
            assert p in poziomy_obecne, (
                f"{domena}: brak zadań na poziomie {p} ({sorted(poziomy_obecne)})")
