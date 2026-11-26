"""test_0399_cs_disjunction_can_cancel_odd_condition — wyodrębnione z tests/test_audit_replay_0010_0013.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_cs_disjunction_can_cancel_odd_condition():
 code='public static double AverageEven(int[] numbers) { var q = numbers.Where(x => (x % 2 != 0 && false) || x % 2 == 0); return q.Any() ? q.Average() : 0; }'
 assert _evaluate(get_task('cs-linq'),code)[0]==1

