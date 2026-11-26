"""test_1558_decimal_equal_to_two_is_equivalent — wyodrębnione z tests/test_shard08_rank_decimal_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_decimal_equal_to_two_is_equivalent():
 t=get_task('mat-rzad')
 for value in ('+2','02','2,0','2.00','2.'):
  assert _evaluate(t,'rząd = '+value)[0]==1,value

