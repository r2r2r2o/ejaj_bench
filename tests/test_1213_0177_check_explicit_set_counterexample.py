"""test_1213_0177_check_explicit_set_counterexample — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0177_check_explicit_set_counterexample():
    task = get_task('wniosk-u-dowody-rozkladowe')
    answer = ('Nie wynika. A = {0}, B = {0,1}, C = {0,2}. Wspólny element 0 należy do '
              'wszystkich trzech zbiorów, lecz element 1 należy do B i nie należy do C, '
              'więc B nie jest podzbiorem C. Dodatkowy warunek A = B wystarczy: wtedy '
              'A zawarte w C oznacza również B zawarte w C.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, 'Nie wynika. A={}, B={1}, C={2}. Warunek A=B wystarczy.')[0] == 1
    assert _evaluate(task, 'Nie wynika. A={0}, B={1}, C={0,2}. Warunek A=B wystarczy.')[0] == 0
    assert _evaluate(task, 'Nie wynika. A={0}, B={0,1}, C={0,1}. Warunek A=B wystarczy.')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

