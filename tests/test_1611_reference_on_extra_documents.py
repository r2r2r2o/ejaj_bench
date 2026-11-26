"""test_1611_reference_on_extra_documents — wyodrębnione z tests/test_shard08_xpath_dynamic_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_reference_on_extra_documents():
 t=get_task('xml-xpath');assert _evaluate(t,t.solution)[0]==1

