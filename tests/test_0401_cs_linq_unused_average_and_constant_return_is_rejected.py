"""test_0401_cs_linq_unused_average_and_constant_return_is_rejected — wyodrębnione z tests/test_audit_replay_0010_0013.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_cs_linq_unused_average_and_constant_return_is_rejected():
 code='public static double AverageEven(int[] numbers) { var q = numbers.Where(x => x % 2 == 0); if (q.Any()) q.Average(); return 0; }'
 assert _evaluate(get_task('cs-linq'),code)[0]==0

