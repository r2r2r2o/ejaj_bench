"""test_2224_f0538_ref_is_1 — wyodrębnione z tests/test_shard10_f0538_no_ranking.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-bindingi")


def test_f0538_ref_is_1():
    assert _evaluate(TASK, TASK.expect or "")[0] == 1.0

