"""test_0620_pulapki_maja_poprawne_odpowiedzi — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_pulapki_maja_poprawne_odpowiedzi():
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    cases = {
        "edge-wiek-odwrotnie": "Siostra: 37 lat",
        "edge-zegar": "Kąt: 7,5°",
        "edge-sznurek": "Kawałki: 10, Cięcia: 9",
        "mat-pulapka-srednia-szybkosci": "Średnia: 40 km/h",
        "prob-bayes-test": "P(chora|+) = 16,7%",
    }
    for key, answer in cases.items():
        task = get_tasks(keys=[key])[0]
        score, detail = _evaluate(task, answer)
        assert score >= 0.75, (key, score, detail)

