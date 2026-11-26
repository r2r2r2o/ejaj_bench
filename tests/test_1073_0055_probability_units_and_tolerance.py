"""test_1073_0055_probability_units_and_tolerance — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0055_probability_units_and_tolerance():
    task = get_task('logika-ryzyko')
    assert _evaluate(task, '0,1%. Prawdopodobieństwo choroby jest bardzo niskie.')[0] == 0
    assert _evaluate(task, '16,7% — większość dodatnich wyników to fałszywe alarmy.')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1

