"""test_1530_polish_country_geography_bindings — wyodrębnione z tests/test_shard08_numeric_matrix_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import itertools

def test_polish_country_geography_bindings():
 t=get_task('wiedza-geografia');values=('Wisła','Rysy','Śniardwy')
 for p in itertools.permutations(values):
  a=', '.join(f'{i+1}) {x}' for i,x in enumerate(p))
  score,_=_evaluate(t,a)
  assert (score==1)==(p==values),a

