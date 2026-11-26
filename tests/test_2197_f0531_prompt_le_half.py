"""test_2197_f0531_prompt_le_half — wyodrębnione z tests/test_shard10_f0531_slicing_dynamic.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-h-obciecie-obiektu")


def test_f0531_prompt_le_half():
    assert _evaluate(TASK, TASK.prompt or "")[0] <= 0.5

