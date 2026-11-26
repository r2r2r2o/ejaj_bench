"""test_1127_0137_replay_is_not_proof_of_duplicate_inserts — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0137_replay_is_not_proof_of_duplicate_inserts():
    task = get_task('dane-v-przyrostowe-ladowanie-i-duplikaty')
    assert 'Nie dowodzą też pełnej idempotencji' in task.solution
    assert 'pobrać zero wierszy' in task.solution
    assert _evaluate(task, task.solution)[0] == 1

