"""test_1512_hardcoded_old_two_fixtures_fail — wyodrębnione z tests/test_shard08_hosts_dynamic_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_hardcoded_old_two_fixtures_fail():
 t=get_task('bash-przetwarzanie')
 bad='''if grep -q 'host=red' logs/app.log; then
 printf 'red 3\\nblue 2\\nUNIKALNE: 2\\n'
else
 printf 'c 4\\nb 2\\na 1\\nUNIKALNE: 3\\n'
fi'''
 assert _evaluate(t,bad)[0]<1

