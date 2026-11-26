"""test_2174_wzorzec_przechodzi — wyodrębnione z tests/test_shard10_f0525_active_direction.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("powerbi-v-relacja-nieaktywna")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0

