"""test_1412_s3_requires_overwriting_stdout_at_exact_output_file — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('redirection',['>> stare.txt','2> stare.txt','> "stare.txt".backup'])
def test_s3_requires_overwriting_stdout_at_exact_output_file(redirection):
    task=get_task('aws-cli-s3')
    score,detail=_evaluate(task,task.solution.replace('> stare.txt',redirection))
    assert score < PASS_THRESHOLD, detail

