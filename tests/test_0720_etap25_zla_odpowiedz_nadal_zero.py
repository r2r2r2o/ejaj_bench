"""test_0720_etap25_zla_odpowiedz_nadal_zero — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap25_zla_odpowiedz_nadal_zero():
    """Poprawka nie może osłabić oceny: 999 zł w odpowiedzi to nadal zero."""
    from localbench.tasks import get_tasks
    from localbench.quality import _evaluate

    task = {t.key: t for t in get_tasks(domains=["matematyka"])}["mat-procent-odwrotny"]
    # wynik ukryty w nawiasie OBLICZENIOWYM nie ratuje złej odpowiedzi
    assert _evaluate(task, "Cena: 999 zł (x·1,2 = 96 → x = 80)")[0] == 0.0
    assert _evaluate(task, "Cena przed podwyżką wynosiła 75 zł.")[0] == 0.0
    # jawnie wskazany (błędny) wynik wygrywa z liczbą gdzieś w treści
    assert _evaluate(task, "\\[\n\\boxed{999}\n\\]")[0] == 0.0
    # proza bez liczby
    assert _evaluate(task, "Nie da się tego obliczyć bez dodatkowych danych.")[0] == 0.0

