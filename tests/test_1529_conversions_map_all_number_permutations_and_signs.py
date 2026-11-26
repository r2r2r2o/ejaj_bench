"""test_1529_conversions_map_all_number_permutations_and_signs — wyodrębnione z tests/test_shard08_numeric_matrix_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import itertools

def test_conversions_map_all_number_permutations_and_signs():
 t=get_task('basic-jednostki');targets=(1000,3600,1000)
 for p in set(itertools.permutations(targets)):
  for signs in itertools.product(('', '-'),repeat=3):
   a=', '.join(f'{i+1}) {signs[i]}{p[i]}' for i in range(3))
   score,_=_evaluate(t,a)
   assert (score==1)==(p==targets and signs==('','','')),a

