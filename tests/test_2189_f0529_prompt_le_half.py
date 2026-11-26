"""test_2189_f0529_prompt_le_half — wyodrębnione z tests/test_shard10_f0529_erase_contract.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-v-uniewaznienie-iteratora")


def test_f0529_prompt_le_half():
    assert _evaluate(TASK, TASK.prompt or "")[0] <= 0.5

