"""test_1166_0010_cs_linq_odd_filter_variants — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('predicate', ['(x % 2) != 0', '0 != x % 2', '(x & 1) == 1', 'Math.Abs(x % 2) == 1', 'x % 2 == -1'])
def test_0010_cs_linq_odd_filter_variants(predicate):
    task = get_task('cs-linq')
    code = f'public static double AverageEven(int[] numbers) {{ var q = numbers.Where(x => {predicate}); return q.Any() ? q.Average() : 0; }}'
    assert _evaluate(task, code)[0] == 0

