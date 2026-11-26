"""test_1167_0010_cs_linq_negated_odd_filter_not_rejected — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0010_cs_linq_negated_odd_filter_not_rejected():
    task = get_task('cs-linq')
    code = 'public static double AverageEven(int[] numbers) { var q = numbers.Where(x => !(x % 2 != 0)); return q.Any() ? q.Average() : 0; }'
    assert _evaluate(task, code)[0] == 1

