"""test_1514_reference_with_dynamic_and_empty_fixtures — wyodrębnione z tests/test_shard08_jq_dynamic_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_reference_with_dynamic_and_empty_fixtures():
 t=get_task('cli-jq');assert _evaluate(t,t.solution)[0]==1

