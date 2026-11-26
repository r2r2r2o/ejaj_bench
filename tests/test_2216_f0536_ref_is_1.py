"""test_2216_f0536_ref_is_1 — wyodrębnione z tests/test_shard10_f0536_handle_vs_node.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-u-shared-ptr-cycle")


def test_f0536_ref_is_1():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0

