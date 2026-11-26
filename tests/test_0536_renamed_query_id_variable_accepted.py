"""test_0536_renamed_query_id_variable_accepted — wyodrębnione z tests/test_cloudwatch_projection_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_renamed_query_id_variable_accepted():
    task=get_task('aws-cli-cloudwatch')
    xml=task.solution.replace('id=$(aws','query_id=$(aws').replace('"$id"','"${query_id}"')
    score,detail=_evaluate(task,xml)
    assert score==1,detail

