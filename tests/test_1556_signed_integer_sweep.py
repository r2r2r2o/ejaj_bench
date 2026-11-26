"""test_1556_signed_integer_sweep — wyodrębnione z tests/test_shard08_rank_decimal_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_signed_integer_sweep():
 t=get_task('mat-rzad')
 for n in range(-100,101):
  for fmt in (str(n),f'{n:+d}',f'{n}.0'):
   assert (_evaluate(t,'rząd = '+fmt)[0]==1)==(n==2),fmt

