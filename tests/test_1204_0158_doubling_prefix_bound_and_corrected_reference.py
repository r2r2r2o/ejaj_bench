"""test_1204_0158_doubling_prefix_bound_and_corrected_reference — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0158_doubling_prefix_bound_and_corrected_reference():
    task = get_task('algorytmika-u-koszt-amortyzowany')
    capacity = 1
    copies = 0
    for n in range(1, 258):
        if n > capacity:
            copies += capacity
            capacity *= 2
        assert copies < 2*n
        assert n + copies < 3*n
        if n == 5:
            assert copies == 7
        if n & (n - 1) == 0:
            assert copies == n - 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert 'mniejsza niż 2n' in task.solution
    assert 'n = 5' in task.solution

