"""test_1189_0159_hash_collision_cost_corrected_prompt — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0159_hash_collision_cost_corrected_prompt():
    task = get_task('alg-v-hash-kolizje')
    assert 'kwadratowego na liniowy' not in task.prompt
    assert 'koszt operacji jest stały' in task.prompt and 'rośnie do liniowego' in task.prompt
    assert sum(range(100)) == 100 * 99 // 2
    assert _evaluate(task, task.solution)[0] == 1

