"""test_1047_0012_weighted_salary — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0012_weighted_salary():
    task = get_task('dane-h-srednia-ze-srednich-bez-wag')
    correct = ('Prawdziwa średnia ważona to 7000 zł. Wagi to 10 i 30 osób, '
               'razem 40 osób: (10*4000+30*8000)/40=7000. '
               'Prezes zaniżył ją o 1000 zł.')
    assert _evaluate(task, correct)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, 'Średnia ważona wynosi 5000 zł. Prezes zawyżył o 1000 zł. 40 osób.')[0] < 1
    assert 'złotych' in task.prompt

