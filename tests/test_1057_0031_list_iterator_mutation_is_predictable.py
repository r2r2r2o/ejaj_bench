"""test_1057_0031_list_iterator_mutation_is_predictable — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0031_list_iterator_mutation_is_predictable():
    task = get_task('debug-h-mutacja-listy')
    xs = [-1, -2, 3]
    for x in xs:
        if x < 0:
            xs.remove(x)
    assert xs == [-2, 3]
    assert 'niezdefiniowany' not in task.solution
    assert _evaluate(task, task.solution)[0] == 1

