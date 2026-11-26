"""test_1463_planet_order_all_pair_swaps_and_rogue_extra — wyodrębnione z tests/test_shard08_generated_matrix.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import itertools

def test_planet_order_all_pair_swaps_and_rogue_extra():
 task=get_task('basic-planety')
 a=['Merkury','Wenus','Ziemia','Mars','Jowisz','Saturn','Uran','Neptun']
 assert _evaluate(task,'Planety: '+', '.join(a))[0]==1
 for i,j in itertools.combinations(range(8),2):
  b=a.copy();b[i],b[j]=b[j],b[i];assert _evaluate(task,'Planety: '+', '.join(b))[0]==0
 for x in ('Pluton','Nieznany','planeta X'):
  assert _evaluate(task,'Planety: '+', '.join(a+[x]))[0]==0

