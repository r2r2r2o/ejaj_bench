"""test_1196_0148_master_multiplication_dot — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0148_master_multiplication_dot():
    task = get_task('alg-master-theorem')
    assert _evaluate(task, 'T(n) = O(n · log n)')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

