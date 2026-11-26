"""test_1460_double_matrix_swap_cross_product — wyodrębnione z tests/test_shard08_generated_matrix.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import itertools

def test_double_matrix_swap_cross_product():
 task=get_task('mat-mnozenie-nieprzemienne')
 ab,ba=[[2,1],[4,3]],[[3,4],[1,2]]
 other=[[[2,4],[1,3]],[[1,2],[3,4]],[[2,1,4,3]],[[2,1],[4,3],[9,9]]]
 for a,b in itertools.product([ab,ba]+other,repeat=2):
  s=f'A·B = {a}\nB·A = {b}'
  assert (_evaluate(task,s)[0]==1)==(a==ab and b==ba),s

