"""test_1105_0111_timestamp_collision_not_duplicate_evidence — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0111_timestamp_collision_not_duplicate_evidence():
    task = get_task('anomalie-duplikaty-czasu')
    assert 'nie dowodzi duplikatów zdarzeń' in task.solution
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

