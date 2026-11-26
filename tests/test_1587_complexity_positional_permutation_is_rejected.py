"""test_1587_complexity_positional_permutation_is_rejected — wyodrębnione z tests/test_shard08_structured.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_complexity_positional_permutation_is_rejected():
 t=get_task('prog-big-o')
 assert _evaluate(t,'1) O(log n), 2) O(n), 3) O(1)')[0]==1
 assert _evaluate(t,'1) O(1), 2) O(log n), 3) O(n)')[0] < PASS_THRESHOLD

