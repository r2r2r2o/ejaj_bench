"""test_1106_0110_level_shift_requires_day_nine — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0110_level_shift_requires_day_nine():
    task = get_task('anomalie-skok-poziomu')
    bad = 'Anomalia zaczyna się w dniu ósmym, potem 400. To skok poziomu utrzymujący się kolejne dni, nie pojedynczy outlier ani stopniowy trend.'
    assert _evaluate(task, bad)[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, 'Dzień 9: zmiana poziomu utrzymuje się, nie jednorazowy outlier ani stopniowy trend.')[0] == 1

