"""test_1280_aws_references_match_bounded_static_checks — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key', ['aws-cli-s3','aws-cli-cloudwatch','aws-lambda-limit'])
def test_aws_references_match_bounded_static_checks(key):
    task=get_task(key)
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail

