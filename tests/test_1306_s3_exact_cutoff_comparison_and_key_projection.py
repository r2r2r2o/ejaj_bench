"""test_1306_s3_exact_cutoff_comparison_and_key_projection — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('mutation', [
 lambda s:s.replace('LastModified<','LastModified<='),
 lambda s:s.replace('].Key','].LastModified'),
 lambda s:"unused='30 * 24 * 60 * 60'\n"+s.replace('30 * 24 * 60 * 60','31 * 24 * 60 * 60'),
])
def test_s3_exact_cutoff_comparison_and_key_projection(mutation):
    task=get_task('aws-cli-s3')
    score,detail=_evaluate(task,mutation(task.solution))
    assert score < PASS_THRESHOLD, detail
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail

