"""test_1206_0164_mixed_result_sign_not_cross_or_volume — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0164_mixed_result_sign_not_cross_or_volume():
    task = get_task('vec-iloczyn-mieszany')
    assert _evaluate(task, 'Wynik: -3; objętość równoległościanu to 3.')[0] == 1
    assert _evaluate(task, 'a × b = [-3, 6, -3]. Wynik: 3.')[0] == 0
    assert _evaluate(task, 'Wynik: -3. Wynik: 3.')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

