"""test_1515_integer_only_filter_fails_fractional_size — wyodrębnione z tests/test_shard08_jq_dynamic_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_integer_only_filter_fails_fractional_size():
 t=get_task('cli-jq')
 bad=t.solution.replace('select(.size > 10)','select(.size > 10 and .size == (.size|floor))')
 assert _evaluate(t,bad)[0]<1

