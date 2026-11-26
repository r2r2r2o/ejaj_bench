"""test_1201_0155_rank_general_and_dependent_cases — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0155_rank_general_and_dependent_cases():
    task = get_task('vec-u-prostopadlosc-wielowymiar')
    answer = ('W R⁴ poprawny wzór na wymiar dopełnienia to n - r, czyli 4-r, gdzie r=rank(A). '
              'Dopełnienie jest jądro układu jednorodnego Ax = 0. Gdy oba podane wektory są '
              'identyczne i niezerowe, r=1 i wymiar wynosi 3. Bez założenia niezależności '
              'nie wolno automatycznie ustalić jednego wymiaru.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, 'Zawsze wymiar 2.')[0] < 2/3

