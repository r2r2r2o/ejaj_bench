"""test_0405_unused_pure_materialized_odd_statistic_does_not_reject_even_result — wyodrębnione z tests/test_audit_replay_0010_0013.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('terminal',['Count','Any'])
@pytest.mark.parametrize('predicate',['x % 2 != 0','(x & 1) == 1','Math.Abs(x % 2) == 1'])
def test_unused_pure_materialized_odd_statistic_does_not_reject_even_result(terminal,predicate):
 code=f'''public static double AverageEven(int[] numbers) {{
 var unused = numbers.Where(x => {predicate}).{terminal}();
 var q = numbers.Where(x => x % 2 == 0);
 return q.Any() ? q.Average() : 0;
}}'''
 assert _evaluate(get_task('cs-linq'),code)[0]==1

