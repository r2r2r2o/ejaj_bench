"""test_0679_two_value_tasks_need_both_numbers — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_two_value_tasks_need_both_numbers():
    """Jedna liczba nie wystarcza do pełnej oceny zadania z dwiema odpowiedziami."""
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    for key, jedna, oczekiwana in (("stat-hard-5-mediana-parzysta", "mediana 9", 0.0),
                                  ("mat-vhard-4-funkcja-kwadratowa", "y_w = -8", 0.5)):
        task = get_tasks(keys=[key])[0]
        assert _evaluate(task, jedna)[0] == oczekiwana, key
        assert _evaluate(task, "lorem ipsum 9")[0] == 0.0, f"{key}: bełkot dał punkty"
        assert _evaluate(task, task.solution)[0] == 1.0, key

