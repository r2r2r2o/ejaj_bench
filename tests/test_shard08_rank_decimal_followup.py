"""Znaki, części dziesiętne i powtarzane sprzeczne etykiety rzędu."""
from localbench.tasks import get_task
from localbench.quality import _evaluate


def test_signed_integer_sweep():
 t=get_task('mat-rzad')
 for n in range(-100,101):
  for fmt in (str(n),f'{n:+d}',f'{n}.0'):
   assert (_evaluate(t,'rząd = '+fmt)[0]==1)==(n==2),fmt


def test_fraction_is_not_integer_prefix():
 t=get_task('mat-rzad')
 for value in ('2.5','2,5','2.0001','2abc'):
  assert _evaluate(t,'rząd = '+value)[0]==0
  assert _evaluate(t,'rząd = 2; rząd = '+value)[0]==0


def test_decimal_equal_to_two_is_equivalent():
 t=get_task('mat-rzad')
 for value in ('+2','02','2,0','2.00','2.'):
  assert _evaluate(t,'rząd = '+value)[0]==1,value
