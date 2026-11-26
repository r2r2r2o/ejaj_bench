"""test_0827_wybranie_b_daje_pelny_punkt — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wybranie_b_daje_pelny_punkt():
    """Druga strona: poprawnie wskazane (B) z uzasadnieniem = 1.0."""
    from localbench.tasks import get_tasks

    zad = {t.key: t for t in get_tasks()}["stat-hard-6-przedzial"]
    ref = zad.solution or zad.expect or ""
    assert zad.evaluator(ref, "")[0] == 1.0, "tekst wzorcowy nie daje 1.0"
    # warianty, w których model wskazuje B na różne sposoby
    for tekst in ("Odpowiedź B. Przedział jest losowy, parametr stały, a C myli rozrzut.",
                  "**B** jest poprawna, bo parametr jest ustalony.",
                  "Wybieram B. Parametr jest stałą liczbą, a C myli rozstęp."):
        ocena, powod = zad.evaluator(tekst, "")
        assert ocena >= 0.66, f"wskazanie B nie zaliczyło: {ocena}, {powod[:60]}"

