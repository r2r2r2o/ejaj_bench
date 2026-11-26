"""test_0782_tolerancja_zaokraglenia_dziala_ale_nie_za_szeroko — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_tolerancja_zaokraglenia_dziala_ale_nie_za_szeroko():
    """`tol` w zadaniu ma działać, ale nie może przepuszczać dowolnej liczby.

    `mat-procent-skladany-lata` ma tol=2 (10 000·1,05³ = 11576,25), więc
    „11 576 zł” i „11576,25 zł” są poprawne, ale „12 000 zł” już nie.
    `fiz-moc` ma tol=0.5, więc „750,5 W” jest poprawne.
    """
    from localbench.tasks import get_tasks

    procent = next(t for t in get_tasks() if t.key == "mat-procent-skladany-lata")
    assert procent.evaluator("Kwota: 11 576 zł")[0] == 1.0
    assert procent.evaluator("Kwota: 11576 zł")[0] == 1.0
    assert procent.evaluator("Kwota: 11576,25 zł")[0] == 1.0
    assert procent.evaluator("Kwota: 12 000 zł")[0] == 0.0

    moc = next(t for t in get_tasks() if t.key == "fiz-moc")
    assert moc.evaluator("P = 750 W")[0] == 1.0
    assert moc.evaluator("P = 750,5 W")[0] == 1.0     # mieści się w tol=0.5
    assert moc.evaluator("P = 800 W")[0] == 0.0

