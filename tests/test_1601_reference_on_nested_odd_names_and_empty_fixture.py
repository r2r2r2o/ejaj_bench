"""test_1601_reference_on_nested_odd_names_and_empty_fixture — wyodrębnione z tests/test_shard08_xargs_nested_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_reference_on_nested_odd_names_and_empty_fixture():
 t=get_task('cli-xargs');assert _evaluate(t,t.solution)[0]==1

