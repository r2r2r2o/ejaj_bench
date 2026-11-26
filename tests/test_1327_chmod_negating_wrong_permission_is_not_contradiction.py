"""test_1327_chmod_negating_wrong_permission_is_not_contradiction — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_chmod_negating_wrong_permission_is_not_contradiction():
    task=get_task('linux-chmod')
    score,detail=_evaluate(task,task.solution+' Grupa nie może zapisywać pliku.')
    assert score==1,detail

