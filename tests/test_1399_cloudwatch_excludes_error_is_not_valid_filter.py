"""test_1399_cloudwatch_excludes_error_is_not_valid_filter — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_cloudwatch_excludes_error_is_not_valid_filter():
    task=get_task('aws-cli-cloudwatch')
    bad=task.solution.replace('level="ERROR"','level!="ERROR"')
    score,detail=_evaluate(task,bad)
    assert score < PASS_THRESHOLD, detail

