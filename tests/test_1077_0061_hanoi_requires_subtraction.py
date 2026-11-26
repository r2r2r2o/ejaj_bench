"""test_1077_0061_hanoi_requires_subtraction — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0061_hanoi_requires_subtraction():
    task = get_task('log-planowanie-hanoi')
    assert _evaluate(task, '3: 2^3 = 8, 4: 2^4 = 16')[0] == 0
    assert _evaluate(task, '3: 7, 4: 15')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1

