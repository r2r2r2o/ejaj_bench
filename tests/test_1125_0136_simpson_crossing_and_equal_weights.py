"""test_1125_0136_simpson_crossing_and_equal_weights — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0136_simpson_crossing_and_equal_weights():
    task = get_task('dane-pulapka-simpson')
    assert 90 > 80 and 10 < 30 and 110 > 100
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

