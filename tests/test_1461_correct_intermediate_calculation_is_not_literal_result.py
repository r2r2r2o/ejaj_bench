"""test_1461_correct_intermediate_calculation_is_not_literal_result — wyodrębnione z tests/test_shard08_generated_matrix.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_correct_intermediate_calculation_is_not_literal_result():
 task=get_task('mat-mnozenie')
 assert _evaluate(task,'A·B = [[1*5+2*7,1*6+2*8],[3*5+4*7,3*6+4*8]] = [[19,22],[43,50]]')[0]==1
 assert _evaluate(task,'A·B = [[19,22],[43,50]] = [[19,22],[50,43]]')[0]==0
 assert _evaluate(task,'A·B = [[19,22],[43,50]]; A·B = [[19,22],[50,43]]')[0]==0

