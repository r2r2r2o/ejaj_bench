"""test_1531_repeated_conflicting_ranks_fail — wyodrębnione z tests/test_shard08_numeric_matrix_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_repeated_conflicting_ranks_fail():
 t=get_task('mat-rzad')
 for n in range(6):
  a=f'rząd = 2; rząd = {n}'
  assert (_evaluate(t,a)[0]==1)==(n==2),a

