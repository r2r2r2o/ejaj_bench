"""test_1107_0112_weighted_latency_and_percentile_counterexample — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0112_weighted_latency_and_percentile_counterexample():
    task = get_task('anom-h-okno-uszrednia-skok')
    assert (9*30000 + 1481*200)/1490 == 380
    assert 'nie samym czasem' in task.solution and 'mogą nie zmienić obu' in task.solution
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

