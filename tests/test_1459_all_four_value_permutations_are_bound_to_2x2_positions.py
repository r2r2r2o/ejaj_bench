"""test_1459_all_four_value_permutations_are_bound_to_2x2_positions — wyodrębnione z tests/test_shard08_generated_matrix.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import itertools

def test_all_four_value_permutations_are_bound_to_2x2_positions():
 task=get_task('mat-mnozenie')
 for p in itertools.permutations((19,22,43,50)):
  s=f'A·B = [[{p[0]},{p[1]}],[{p[2]},{p[3]}]]'
  assert (_evaluate(task,s)[0]==1)==(p==(19,22,43,50)),s

