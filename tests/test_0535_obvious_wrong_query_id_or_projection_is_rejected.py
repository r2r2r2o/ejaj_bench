"""test_0535_obvious_wrong_query_id_or_projection_is_rejected — wyodrębnione z tests/test_cloudwatch_projection_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('mutation',[
 lambda s:s.replace('--query-id "$id"','--query-id "wrong-id"'),
 lambda s:s.replace('--query status','--query results'),
 lambda s:s.replace('--query results --output json','--query status --output json'),
])
def test_obvious_wrong_query_id_or_projection_is_rejected(mutation):
    task=get_task('aws-cli-cloudwatch')
    score,detail=_evaluate(task,mutation(task.solution))
    assert score < PASS_THRESHOLD, detail

