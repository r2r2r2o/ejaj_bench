"""test_1603_empty_input_without_r_is_rejected — wyodrębnione z tests/test_shard08_xargs_nested_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_empty_input_without_r_is_rejected():
 t=get_task('cli-xargs');bad=t.solution.replace('xargs -0 -r rm --','xargs -0 rm --')
 assert _evaluate(t,bad)[0]<1

