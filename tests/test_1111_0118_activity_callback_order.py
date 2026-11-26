"""test_1111_0118_activity_callback_order — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0118_activity_callback_order():
    task = get_task('android-cykl-zycia')
    assert _evaluate(task, 'onResume → onStart → onCreate; stan odczytaj z Bundle.')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1

