"""test_1528_water_exact_integer_masses_with_signs — wyodrębnione z tests/test_shard08_numeric_matrix_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import itertools

def test_water_exact_integer_masses_with_signs():
 t=get_task('basic-pierwiastek-h2o')
 for n,sign in itertools.product(range(0,201),('','+','-')):
  a=f'Wzór: H2O, Masa: {sign}{n} u'
  score,_=_evaluate(t,a)
  assert (score==1)==(n==18 and sign!='-'),a

