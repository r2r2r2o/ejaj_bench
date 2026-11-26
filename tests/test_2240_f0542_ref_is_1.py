"""test_2240_f0542_ref_is_1 — wyodrębnione z tests/test_shard10_f0542_scoped_queue.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-v-kolejka-niezawodna")


def test_f0542_ref_is_1():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0

