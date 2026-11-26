"""test_0783_zadanie_wymagajace_uzasadnienia_nie_przyjmuje_golej_liczby — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_zadanie_wymagajace_uzasadnienia_nie_przyjmuje_golej_liczby():
    """Zadanie „podaj liczbę I wyjaśnij” nie może brać punktu za samo „42”.

    Przebieg negatywny (wariant „42”) pokazał, że `rozum-ciag` dawał pełny punkt
    odpowiedzi bez zasady ciągu, choć prompt wymaga uzasadnienia w drugiej linii.
    """
    from localbench.tasks import get_tasks

    ciag = next(t for t in get_tasks() if t.key == "rozum-ciag")
    assert ciag.evaluator("42")[0] == 0.0
    assert ciag.evaluator("Następna: 42")[0] == 0.0
    ocena, _ = ciag.evaluator("Następna: 42\nZasada: każdy wyraz to n*(n+1), różnice rosną o dwa")
    assert ocena == 1.0
    # wzorzec zadania nadal musi przechodzić
    assert ciag.evaluator(ciag.solution)[0] == 1.0

