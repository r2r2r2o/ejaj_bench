"""test_1153_0010_cs_linq_odd_predicate_not_full_credit — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0010_cs_linq_odd_predicate_not_full_credit():
    task = get_task('cs-linq')
    bad = 'public static double AverageEven(int[] numbers) { var q = numbers.Where(x => x % 2 != 0); return q.Any() ? q.Average() : 0; }'
    assert _evaluate(task, bad)[0] == 0
    assert _evaluate(task, bad.replace('!= 0', '== 1'))[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.solution + '\n// Where(x => x % 2 != 0)')[0] == 1

