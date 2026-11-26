"""test_1281_aws_missing_contract_does_not_get_full_credit — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,answer', [
 ('aws-cli-s3', 'aws s3api list-objects-v2 --bucket acme-logs --prefix wrong --query Contents --output text > stare.txt'),
 ('aws-cli-cloudwatch', 'aws logs start-query --log-group-name /aws/lambda/api --start-time 0 --end-time 1 --query-string "filter level=ERROR | stats count(*) by endpoint" --query queryId --output text'),
 ('aws-lambda-limit','Asynchroniczne SQS i polling. Nie podnoś timeout.'),
])
def test_aws_missing_contract_does_not_get_full_credit(key, answer):
    score,detail=_evaluate(get_task(key),answer)
    assert score<1,detail

