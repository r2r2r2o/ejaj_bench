"""test_1075_0057_sets_exact_bounded_fields — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0057_sets_exact_bounded_fields():
    task = get_task('log-notacja-zbiorow')
    bad = 'A∩B: {1,2,3,4,5,6,7,8}, A∪B: {1,2,3,4,5,6,7,8}, A∖B: {1,2,3,4,5,6,7,8}, |A∩B|: 8'
    assert _evaluate(task, bad)[0] == 0.25
    assert _evaluate(task, task.solution)[0] == 1

