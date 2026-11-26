"""test_1561_positional_formats_and_steps — wyodrębnione z tests/test_shard08_reference_semantics.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_positional_formats_and_steps():
 t=get_task('prog-big-o')
 assert _evaluate(t,'1) binarne O(log n), 2) insert O(n), 3) dict średnio O(1), najgorszy przypadek O(n)')[0]==1
 t=get_task('mat-mnozenie')
 assert _evaluate(t,'A·B = [[1*5+2*7,1*6+2*8],[3*5+4*7,3*6+4*8]] = [[19,22],[43,50]]')[0]==1

