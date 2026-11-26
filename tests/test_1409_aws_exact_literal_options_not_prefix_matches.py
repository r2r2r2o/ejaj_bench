"""test_1409_aws_exact_literal_options_not_prefix_matches — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,before,after', [
 ('aws-cli-s3','--bucket acme-logs','--bucket acme-logs-other'),
 ('aws-cli-s3','--prefix 2026/','--prefix 2026/other'),
 ('aws-cli-s3','--output text','--output text-other'),
 ('aws-cli-s3','> stare.txt','> stare.txt.backup'),
 ('aws-cli-cloudwatch','--log-group-name /aws/lambda/api','--log-group-name /aws/lambda/api-extra'),
])
def test_aws_exact_literal_options_not_prefix_matches(key,before,after):
    task=get_task(key)
    assert before in task.solution
    score,detail=_evaluate(task,task.solution.replace(before,after))
    assert score < PASS_THRESHOLD, detail

