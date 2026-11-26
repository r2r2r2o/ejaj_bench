"""test_1916_status_w_szablonie_przechodzi — wyodrębnione z tests/test_shard10_f0467_error_status.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-async-error")


def test_status_w_szablonie_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0

