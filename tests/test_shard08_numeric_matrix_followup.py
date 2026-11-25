"""Wyliczone deterministyczne rodziny: liczby, znaki i mapowanie pozycji."""
import itertools
from localbench.tasks import get_task
from localbench.quality import _evaluate


def test_water_exact_integer_masses_with_signs():
 t=get_task('basic-pierwiastek-h2o')
 for n,sign in itertools.product(range(0,201),('','+','-')):
  a=f'Wzór: H2O, Masa: {sign}{n} u'
  score,_=_evaluate(t,a)
  assert (score==1)==(n==18 and sign!='-'),a


def test_conversions_map_all_number_permutations_and_signs():
 t=get_task('basic-jednostki');targets=(1000,3600,1000)
 for p in set(itertools.permutations(targets)):
  for signs in itertools.product(('', '-'),repeat=3):
   a=', '.join(f'{i+1}) {signs[i]}{p[i]}' for i in range(3))
   score,_=_evaluate(t,a)
   assert (score==1)==(p==targets and signs==('','','')),a


def test_polish_country_geography_bindings():
 t=get_task('wiedza-geografia');values=('Wisła','Rysy','Śniardwy')
 for p in itertools.permutations(values):
  a=', '.join(f'{i+1}) {x}' for i,x in enumerate(p))
  score,_=_evaluate(t,a)
  assert (score==1)==(p==values),a


def test_repeated_conflicting_ranks_fail():
 t=get_task('mat-rzad')
 for n in range(6):
  a=f'rząd = 2; rząd = {n}'
  assert (_evaluate(t,a)[0]==1)==(n==2),a
