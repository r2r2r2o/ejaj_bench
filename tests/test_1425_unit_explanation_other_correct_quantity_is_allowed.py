"""test_1425_unit_explanation_other_correct_quantity_is_allowed — wyodrębnione z tests/test_shard08_binding_second_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_unit_explanation_other_correct_quantity_is_allowed():
 t=get_task('basic-jednostki')
 assert _evaluate(t,'1) 1000 m, 2) 3600 s, 3) 1000 B (KiB to 1024 B)')[0]==1

