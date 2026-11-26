"""test_1081_0065_to_0067_logic_responses — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0065_to_0067_logic_responses():
    task = get_task('fil-b-negacja')
    assert _evaluate(task, 'TAK')[0] == 1
    assert _evaluate(task, '```python\n' + task.solution + '\n```')[0] == 1
    assert _evaluate(task, 'NIE')[0] == 0
    task = get_task('fil-b-prawo-wylaczonego')
    assert _evaluate(task, 'Zasada dwuwartościowości (biwalencji).')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    task = get_task('fil-e-kontrapozycja')
    assert _evaluate(task, 'Jeśli liczba nie jest podzielna przez 2, to jest podzielna przez 4.')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1

