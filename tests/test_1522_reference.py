"""test_1522_reference — wyodrębnione z tests/test_shard08_logs_dynamic_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_reference():
 t=get_task('bash-logi-bledow');assert _evaluate(t,t.solution)[0]==1

