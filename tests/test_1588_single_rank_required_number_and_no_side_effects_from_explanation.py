"""test_1588_single_rank_required_number_and_no_side_effects_from_explanation — wyodrębnione z tests/test_shard08_structured.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_single_rank_required_number_and_no_side_effects_from_explanation():
 t=get_task('mat-rzad')
 assert _evaluate(t,'rząd = 2')[0]==1
 assert _evaluate(t,'rząd = 1 (liczby 1, 2 i 3 występują w macierzy)')[0]==0

