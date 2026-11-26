"""test_1208_0166_elimination_without_inverse — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0166_elimination_without_inverse():
    task = get_task('vec-u-rozklad-na-baze')
    answer = ('Ponieważ wektory bazowe nie są prostopadłe, rzuty mieszają składowe. '
              'Zbuduj układ równań v = α b1 + β b2, w którym α i β są niewiadomymi '
              'współczynnikami. Rozwiąż ten układ eliminacją Gaussa, bez osobnego '
              'obliczania funkcji macierzy.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

