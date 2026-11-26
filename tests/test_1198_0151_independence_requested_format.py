"""test_1198_0151_independence_requested_format — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0151_independence_requested_format():
    task = get_task('vec-wymiar-przestrzeni')
    assert _evaluate(task, 'det = 1, niezależne: tak')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    for bad in ('det = 10, niezależne: tak', 'det = 1, niezależne: nie', task.prompt):
        assert _evaluate(task, bad)[0] < 2/3

