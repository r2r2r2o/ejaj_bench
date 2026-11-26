"""test_0671_difficulty_levels_are_reported — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_difficulty_levels_are_reported():
    """Poziom 5 musi trafić do podsumowania z etykietą, inaczej raport go ukryje."""
    from localbench.quality import summarize

    records = [{"key": f"t{i}", "domain": "logika", "difficulty": d, "score": 1.0}
               for i, d in enumerate([1, 3, 4, 5])]
    wynik = summarize(records)["by_difficulty"]
    assert set(wynik) == {"d1", "d3", "d4", "d5"}
    assert wynik["d5"]["label"] == "ekstremalne"
    assert wynik["d4"]["label"] == "bardzo trudne"

