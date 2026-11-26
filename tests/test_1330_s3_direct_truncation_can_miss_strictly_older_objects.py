"""test_1330_s3_direct_truncation_can_miss_strictly_older_objects — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('fmt',["%Y-%m-%dT%H:%M:%S.000Z","%Y-%m-%dT%H:%M:%S.%3NZ"])
def test_s3_direct_truncation_can_miss_strictly_older_objects(fmt):
    reference=get_task('aws-cli-s3').solution
    aws_line=reference.splitlines()[-1]
    old="cutoff=$(date -u -d '30 days ago' +'"+fmt+"')\n"+aws_line
    score,detail=_evaluate(get_task('aws-cli-s3'),old)
    assert score < PASS_THRESHOLD, detail

