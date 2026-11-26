"""test_1144_0025_bind_quadratic_quantities — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0025_bind_quadratic_quantities():
    task = get_task('mat-vhard-4-funkcja-kwadratowa')
    assert _evaluate(task, 'y_w = 6, suma miejsc zerowych = -8.')[0] == 0
    assert _evaluate(task, 'y_w = -8, suma miejsc zerowych = 6.')[0] == 1
    assert _evaluate(task, '-8, 6')[0] == 1
    assert _evaluate(task, '6, -8')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

