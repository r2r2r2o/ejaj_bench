"""test_1066_0050_breakpoint_is_not_synchronization — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0050_breakpoint_is_not_synchronization():
    task = get_task('debug-u-wyscig')
    assert 'nie jest synchronizacją' in task.solution
    assert _evaluate(task, task.solution)[0] == 1

