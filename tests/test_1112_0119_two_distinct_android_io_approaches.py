"""test_1112_0119_two_distinct_android_io_approaches — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0119_two_distinct_android_io_approaches():
    task = get_task('android-pulapka-ui-watku')
    one = 'Blokujące I/O zawiesza UI. Executor w tle, wynik przez runOnUiThread na wątek główny.'
    assert _evaluate(task, one)[0] < 2 / 3
    assert _evaluate(task, task.solution)[0] == 1

