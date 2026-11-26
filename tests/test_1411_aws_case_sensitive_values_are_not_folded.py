"""test_1411_aws_case_sensitive_values_are_not_folded — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,before,after', [
 ('aws-cli-s3','acme-logs','ACME-LOGS'),
 ('aws-cli-s3','stare.txt','Stare.txt'),
 ('aws-cli-s3','LastModified','lastmodified'),
 ('aws-cli-cloudwatch','/aws/lambda/api','/aws/lambda/API'),
 ('aws-cli-cloudwatch','"ERROR"','"error"'),
 ('aws-cli-cloudwatch','Complete)', 'complete)'),
])
def test_aws_case_sensitive_values_are_not_folded(key,before,after):
    task=get_task(key)
    assert before in task.solution
    score,detail=_evaluate(task,task.solution.replace(before,after))
    assert score < PASS_THRESHOLD, detail

