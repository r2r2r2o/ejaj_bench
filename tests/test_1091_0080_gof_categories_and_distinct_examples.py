"""test_1091_0080_gof_categories_and_distinct_examples — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0080_gof_categories_and_distinct_examples():
    task = get_task('wzorce-podstawy')
    good = 'Kreacyjne: Builder, Prototype. Strukturalne: Adapter, Decorator. Behawioralne: Observer, Strategy.'
    wrong = 'Kreacyjne: Adapter, Decorator. Strukturalne: Observer, Strategy. Behawioralne: Builder, Prototype.'
    duplicate = 'Kreacyjne: Builder, Builder. Strukturalne: Adapter, Decorator. Behawioralne: Observer, Strategy.'
    assert _evaluate(task, good)[0] == 1
    assert _evaluate(task, wrong)[0] == 0
    assert _evaluate(task, duplicate)[0] < 1
    assert _evaluate(task, task.solution)[0] == 1

