"""test_1947_prompt_ponizej_progu — wyodrębnione z tests/test_shard10_f0473_fn_union_pair.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-v-rozpoznanie-unii-funkcja")


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3

