"""test_1538_negative_number_of_cells_not_full — wyodrębnione z tests/test_shard08_powers_binding_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_negative_number_of_cells_not_full():
 t=get_task('wiedza-nauka')
 assert _evaluate(t,'1) K\n2) wat\n3) -10^13 komórek')[0]<1

