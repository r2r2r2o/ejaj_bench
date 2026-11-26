"""test_0764_pulapka_kolejnosc_nie_placi_za_wynik_pulapki — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_pulapka_kolejnosc_nie_placi_za_wynik_pulapki():
    """W `mat-pulapka-kolejnosc` wynik 1 to PUŁAPKA (6÷(2·3)), nie odpowiedź."""
    t = get_tasks(keys=["mat-pulapka-kolejnosc"])[0]
    assert _evaluate(t, t.solution)[0] == 1.0
    for zle in ("1", "Wynik: 1", "99", "123"):
        assert _evaluate(t, zle)[0] == 0.0, zle

