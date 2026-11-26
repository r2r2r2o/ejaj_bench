"""test_1400_cloudwatch_count_by_different_field_is_not_requested_aggregation — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_cloudwatch_count_by_different_field_is_not_requested_aggregation():
    task=get_task('aws-cli-cloudwatch')
    bad=task.solution.replace('by endpoint', 'by host') + '\necho endpoint'
    score,detail=_evaluate(task,bad)
    assert score < PASS_THRESHOLD, detail

