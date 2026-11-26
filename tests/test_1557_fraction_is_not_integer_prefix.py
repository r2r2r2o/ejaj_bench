"""test_1557_fraction_is_not_integer_prefix — wyodrębnione z tests/test_shard08_rank_decimal_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_fraction_is_not_integer_prefix():
 t=get_task('mat-rzad')
 for value in ('2.5','2,5','2.0001','2abc'):
  assert _evaluate(t,'rząd = '+value)[0]==0
  assert _evaluate(t,'rząd = 2; rząd = '+value)[0]==0

