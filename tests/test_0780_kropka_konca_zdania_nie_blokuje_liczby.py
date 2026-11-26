"""test_0780_kropka_konca_zdania_nie_blokuje_liczby — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_kropka_konca_zdania_nie_blokuje_liczby():
    """„Średnia: 5.” musi dostać punkt — kropka to koniec zdania, nie ułamek.

    Pułapka przy naprawie granicy liczby: zbyt szeroki lookahead `(?!…)` blokował
    też kropkę kończącą zdanie i psuł 7 zadań w rejestrze.
    """
    from localbench.tasks import get_tasks

    for klucz, odp in (("basic-srednia", "Średnia: 5."),
                       ("basic-mediana-3", "Mediana: 7."),
                       ("mat-wyznacznik-3x3", "det = −3.")):
        zadanie = next(t for t in get_tasks() if t.key == klucz)
        ocena, powod = zadanie.evaluator(odp)
        assert ocena == 1.0, f"{klucz}: {powod}"

