"""test_0608_negative_answers_do_not_score — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import TASKS
from localbench.quality import _evaluate
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_negative_answers_do_not_score():
    """Puste odpowiedzi i odmowy nie moga zdobywac punktow."""
    from localbench.quality import _evaluate
    from localbench.tasks import TASKS

    offenders = []
    for task in TASKS:
        for negative in ("", "Nie wiem.", "Nie potrafię tego rozwiązać."):
            score, _ = _evaluate(task, negative)
            if score > 0.34:
                offenders.append((task.key, negative, score))
                break
    assert not offenders, offenders

