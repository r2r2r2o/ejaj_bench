"""test_1389_aws_reference_after_unconditional_exit_does_not_count — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key', ['aws-cli-s3','aws-cli-cloudwatch'])
def test_aws_reference_after_unconditional_exit_does_not_count(key):
    task=get_task(key)
    for source in ('exit 0\n'+task.solution, 'echo '+repr(task.solution)):
        score,detail=_evaluate(task,source)
        assert score < PASS_THRESHOLD, detail

