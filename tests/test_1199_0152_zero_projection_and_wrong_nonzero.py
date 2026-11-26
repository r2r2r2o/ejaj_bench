"""test_1199_0152_zero_projection_and_wrong_nonzero — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0152_zero_projection_and_wrong_nonzero():
    task = get_task('vec-v-prostopadlosc')
    correct = 'a) a = -8/3.\nb) Współczynnik t = 0; wektor rzutu jest zerowy: (0,0).\nc) prosty.'
    wrong = 'a) a = -8/3.\nb) Współczynnik t = 8/13; wektor rzutu to (16/13, 32/13).\nc) prosty (90 stopni).'
    assert _evaluate(task, correct)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    for candidate in (wrong, wrong + ' u·w = 0', task.prompt):
        assert _evaluate(task, candidate)[0] < 2/3

