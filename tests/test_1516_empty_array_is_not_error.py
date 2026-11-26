"""test_1516_empty_array_is_not_error — wyodrębnione z tests/test_shard08_jq_dynamic_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_empty_array_is_not_error():
 t=get_task('cli-jq')
 bad=t.solution.replace('jq -r','jq -er')
 assert _evaluate(t,bad)[0]<1

