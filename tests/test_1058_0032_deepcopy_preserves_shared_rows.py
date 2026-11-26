"""test_1058_0032_deepcopy_preserves_shared_rows — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import copy
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0032_deepcopy_preserves_shared_rows():
    import copy
    rows = copy.deepcopy([[0] * 3] * 3)
    assert rows[0] is rows[1]
    good = [[0] * 3 for _ in range(3)]
    assert good[0] is not good[1]
    task = get_task('debug-v-referencja-wspoldzielona')
    assert _evaluate(task, task.solution)[0] == 1
    assert 'statyczna' in task.solution

