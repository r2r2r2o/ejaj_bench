"""test_0398_cs_odd_conjunction_is_still_rejected — wyodrębnione z tests/test_audit_replay_0010_0013.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_cs_odd_conjunction_is_still_rejected():
 code='public static double AverageEven(int[] numbers) { var q = numbers.Where(x => (x % 2 != 0) && x != 1); return q.Any() ? q.Average() : 0; }'
 assert _evaluate(get_task('cs-linq'),code)[0]==0

