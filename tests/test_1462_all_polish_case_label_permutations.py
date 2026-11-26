"""test_1462_all_polish_case_label_permutations — wyodrębnione z tests/test_shard08_generated_matrix.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import itertools

def test_all_polish_case_label_permutations():
 task=get_task('pl-gramatyka-przypadki')
 labels=('M','D','C','B','N','Ms','W');answers=('kot','kota','kotu','kota','kotem','kocie','kocie')
 # Repeated answers are mathematically indistinguishable; exact tuples decide oracle.
 for p in set(itertools.permutations(answers)):
  s=', '.join(f'{k}: {v}' for k,v in zip(labels,p))
  assert (_evaluate(task,s)[0]==1)==(p==answers),s

