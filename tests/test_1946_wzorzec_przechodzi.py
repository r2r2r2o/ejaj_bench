"""test_1946_wzorzec_przechodzi — wyodrębnione z tests/test_shard10_f0473_fn_union_pair.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-v-rozpoznanie-unii-funkcja")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0

