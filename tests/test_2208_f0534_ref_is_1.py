"""test_2208_f0534_ref_is_1 — wyodrębnione z tests/test_shard10_f0534_return_exception.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-h-referencja-do-obiektu-tymczasowego")


def test_f0534_ref_is_1():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0

