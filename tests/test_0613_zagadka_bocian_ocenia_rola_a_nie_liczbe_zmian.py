"""test_0613_zagadka_bocian_ocenia_rola_a_nie_liczbe_zmian — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_zagadka_bocian_ocenia_rola_a_nie_liczbe_zmian():
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    task = get_tasks(keys=["zagadka-bocian"])[0]
    assert _evaluate(task, task.solution)[0] >= 0.99
    assert _evaluate(task, "Odpowiedź: 0 razy.")[0] >= 0.6
    for wrong in ("Odpowiedź: 3 razy", "Odpowiedź: 6", "Nie wiem."):
        assert _evaluate(task, wrong)[0] <= 0.34, wrong

