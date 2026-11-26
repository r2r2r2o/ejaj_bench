"""test_1455_swapped_matrix_chain_costs — wyodrębnione z tests/test_shard08_domain_permutations_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import itertools

def test_swapped_matrix_chain_costs():
 t=get_task('mac-u-mnozenie-macierzy-kolejnosc')
 for left,right in itertools.permutations(('75 000','7 500 000')):
  text=f'Wymiary 10, 1000, 5; łączność i kolejność; dynamiczne programowanie. Lewo: {left}, prawo: {right}.'
  score=_evaluate(t,text)[0]
  if left=='75 000':assert score==1,text
  else:assert score < PASS_THRESHOLD, text

