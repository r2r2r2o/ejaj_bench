"""test_1228_0147_complexity_bound_to_label — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

def test_0147_complexity_bound_to_label():
    task = get_task('alg-notacja-o')
    wrong = 'a (bąbelkowe): O(n log n), b (scalanie): O(n²), c (wyszukiwanie): O(n).'
    assert _evaluate(task, wrong)[0] == pytest.approx(1/3)
    assert _evaluate(task, 'a: O(n^2), b: O(n·log n), c: O(n).')[0] == 1
    assert _evaluate(task, 'a: O(n²), a: O(n), b: O(n log n), c: O(n).')[0] == pytest.approx(2/3)
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

