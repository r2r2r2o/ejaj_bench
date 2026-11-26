"""test_0402_cs_linq_correct_zero_branch_and_expression_body_are_not_constant_returns — wyodrębnione z tests/test_audit_replay_0010_0013.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('code',[
 'public static double AverageEven(int[] numbers) { var q = numbers.Where(x => x % 2 == 0); if (!q.Any()) return 0; return q.Average(); }',
 'public static double AverageEven(int[] numbers) => numbers.Where(x => x % 2 == 0).DefaultIfEmpty(0).Average(); double Other() { return 0; }',
])
def test_cs_linq_correct_zero_branch_and_expression_body_are_not_constant_returns(code):
 assert _evaluate(get_task('cs-linq'),code)[0]==1

