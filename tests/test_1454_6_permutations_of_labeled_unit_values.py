"""test_1454_6_permutations_of_labeled_unit_values — wyodrębnione z tests/test_shard08_domain_permutations_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import itertools

def test_6_permutations_of_labeled_unit_values():
 t=get_task('wiedza-h-przeliczniki')
 for p in itertools.permutations(('735,5','1024','-273,15')):
  text=f'a) {p[0]} W, b) {p[1]} B, c) {p[2]} °C; system binarny.'
  score=_evaluate(t,text)[0]
  assert (score==1)==(p==('735,5','1024','-273,15')),text

