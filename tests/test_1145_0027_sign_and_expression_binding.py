"""test_1145_0027_sign_and_expression_binding — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0027_sign_and_expression_binding():
    task = get_task('mat-h-kolejnosc-dzialan-potegi')
    assert _evaluate(task, '−3² = −9 oraz (−3)² = −9. Nawias nie zmienia potęgowania.')[0] == 1 / 3
    assert _evaluate(task, '−3² = −9 oraz (−3)² = 9. Nawias zmienia pierwszeństwo potęgowania.')[0] == 2 / 3
    assert _evaluate(task, '-9 i 9: potęgowanie ma pierwszeństwo, nawias obejmuje znak.')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

