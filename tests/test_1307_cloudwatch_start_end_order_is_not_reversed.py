"""test_1307_cloudwatch_start_end_order_is_not_reversed — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_cloudwatch_start_end_order_is_not_reversed():
    task=get_task('aws-cli-cloudwatch')
    bad=task.solution.replace('--start-time "$start" --end-time "$end"','--start-time "$end" --end-time "$start"')
    score,detail=_evaluate(task,bad)
    assert score < PASS_THRESHOLD, detail
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail

