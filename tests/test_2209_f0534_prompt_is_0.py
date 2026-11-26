"""test_2209_f0534_prompt_is_0 — wyodrębnione z tests/test_shard10_f0534_return_exception.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-h-referencja-do-obiektu-tymczasowego")


def test_f0534_prompt_is_0():
    assert _evaluate(TASK, TASK.prompt or "")[0] == 0.0

