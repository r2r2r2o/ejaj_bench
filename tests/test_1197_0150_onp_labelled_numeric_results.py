"""test_1197_0150_onp_labelled_numeric_results — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0150_onp_labelled_numeric_results():
    task = get_task('alg-onp')
    assert _evaluate(task, '1) 35, 2) 6.0')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    for bad in ('1) 350, 2) 60', '1) 6, 2) 35', '1) 35, 2) 6, 2) 7', task.prompt):
        assert _evaluate(task, bad)[0] < 2/3

