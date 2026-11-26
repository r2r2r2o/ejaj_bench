"""test_1055_review_0029_rollback_keeps_two_versions — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_review_0029_rollback_keeps_two_versions():
    task = get_task('bledy-u-konfiguracja-na-dwoch-maszynach')
    assert 'nie tworzy' in task.solution.lower()
    assert 'v1, v1, v2' in task.solution
    assert _evaluate(task, task.solution)[0] == 1

