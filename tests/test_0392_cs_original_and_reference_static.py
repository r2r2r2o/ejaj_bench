"""test_0392_cs_original_and_reference_static — wyodrębnione z tests/test_audit_replay_0010_0013.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

CS_ODD='public static double AverageEven(int[] numbers) { var q = numbers.Where(x => x % 2 != 0); return q.Any() ? q.Average() : 0; }'


def test_cs_original_and_reference_static():
 t=get_task('cs-linq')
 assert _evaluate(t,CS_ODD)[0]==0
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

