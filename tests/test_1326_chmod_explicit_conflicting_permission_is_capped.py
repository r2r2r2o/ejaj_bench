"""test_1326_chmod_explicit_conflicting_permission_is_capped — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('claim',[
 'Grupa może zapisywać plik.',
 'Inni mogą czytać plik.',
 'Właściciel może uruchamiać plik.',
])
def test_chmod_explicit_conflicting_permission_is_capped(claim):
    task=get_task('linux-chmod')
    score,detail=_evaluate(task,task.solution+' '+claim)
    assert score < PASS_THRESHOLD, detail

