"""test_1070_0044_kotlin_map_get_is_nullable — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0044_kotlin_map_get_is_nullable():
    task = get_task('kt-h-zakres-null')
    assert 'zwraca V?' in task.solution
    assert _evaluate(task, task.solution)[0] == 1

