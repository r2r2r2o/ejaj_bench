"""test_1221_0149_knapsack_items_by_index — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0149_knapsack_items_by_index():
    from itertools import combinations
    task = get_task('alg-plecak-has_num')
    items = [(1, 1), (3, 4), (4, 5), (5, 7)]
    choices = [(sum(items[i][1] for i in combo), combo) for n in range(5)
               for combo in combinations(range(4), n)
               if sum(items[i][0] for i in combo) <= 7]
    assert max(choices) == (9, (1, 2))
    assert sum(value == 9 for value, _ in choices) == 1
    assert _evaluate(task, 'Wartość: 9, przedmioty: drugi i trzeci z podanej listy.')[0] == 1
    assert _evaluate(task, 'Wartość: 9, przedmioty: 2 i 3.')[0] == 1
    for wrong in ('Wartość: 9, przedmioty: pierwszy i trzeci.',
                  'Wartość: 9, przedmioty: 2 i 3 i 4.',
                  'Wartość: 19, przedmioty: drugi i trzeci.', task.prompt):
        assert _evaluate(task, wrong)[0] < 2/3
    assert _evaluate(task, task.solution)[0] == 1

