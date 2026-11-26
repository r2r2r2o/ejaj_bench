"""test_2237_f0541_prompt_is_0 — wyodrębnione z tests/test_shard10_f0541_deployment.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-v-binding-dobor")


def test_f0541_prompt_is_0():
    assert _evaluate(TASK, TASK.prompt or "")[0] == 0.0

