"""test_1349_incomplete_aws_contract_does_not_cross_threshold — wyodrębnione z tests/test_shard07_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

def score(key, answer):
    return _evaluate(get_task(key), answer)[0]


@pytest.mark.parametrize('key,bad', [
 ('aws-cli-s3', "cutoff='niedawno'; aws s3api list-objects-v2 --bucket acme-logs --prefix 2026/ --query \"Contents[?LastModified<`$cutoff`].Key\" --output text > stare.txt"),
 ('aws-cli-cloudwatch', "end=$(date +%s); start=$((end-900)); aws logs start-query --log-group-name /aws/lambda/api --start-time $start --end-time $end --query-string 'filter level=ERROR | stats count(*) by endpoint' --query queryId --output text"),
])
def test_incomplete_aws_contract_does_not_cross_threshold(key,bad):
    assert score(key,bad) < PASS_THRESHOLD

