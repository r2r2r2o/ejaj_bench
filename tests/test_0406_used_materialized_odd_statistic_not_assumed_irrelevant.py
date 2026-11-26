"""test_0406_used_materialized_odd_statistic_not_assumed_irrelevant — wyodrębnione z tests/test_audit_replay_0010_0013.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('terminal',['Count','Any'])
def test_used_materialized_odd_statistic_not_assumed_irrelevant(terminal):
 code=f'''public static double AverageEven(int[] numbers) {{
 var result = numbers.Where(x => x % 2 != 0).{terminal}();
 var q = numbers.Where(x => x % 2 == 0);
 return result ? q.Average() : 0;
}}''' if terminal=='Any' else f'''public static double AverageEven(int[] numbers) {{
 var result = numbers.Where(x => x % 2 != 0).{terminal}();
 var q = numbers.Where(x => x % 2 == 0);
 return result > 0 ? q.Average() : 0;
}}'''
 assert _evaluate(get_task('cs-linq'),code)[0]==0

