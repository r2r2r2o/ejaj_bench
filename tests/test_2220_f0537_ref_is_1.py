"""test_2220_f0537_ref_is_1 — wyodrębnione z tests/test_shard10_f0537_distinct_contract.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-kontrakt")


def test_f0537_ref_is_1():
    assert _evaluate(TASK, TASK.expect or "")[0] == 1.0

