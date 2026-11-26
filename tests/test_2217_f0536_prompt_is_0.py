"""test_2217_f0536_prompt_is_0 — wyodrębnione z tests/test_shard10_f0536_handle_vs_node.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-u-shared-ptr-cycle")


def test_f0536_prompt_is_0():
    assert _evaluate(TASK, TASK.prompt or "")[0] == 0.0

