"""test_1600_reversed_output_and_no_delete_fail — wyodrębnione z tests/test_shard08_xargs_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_reversed_output_and_no_delete_fail():
 t=get_task('cli-xargs')
 a=t.solution.replace('-k1,1nr', '-k1,1n')
 assert _evaluate(t,a)[0]<1
 b=t.solution.replace('xargs -0 -r rm --','xargs -0 -r printf %s')
 assert _evaluate(t,b)[0]<1

