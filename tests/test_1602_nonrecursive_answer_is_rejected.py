"""test_1602_nonrecursive_answer_is_rejected — wyodrębnione z tests/test_shard08_xargs_nested_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_nonrecursive_answer_is_rejected():
 t=get_task('cli-xargs');bad=t.solution.replace('find build -type f', 'find build -maxdepth 1 -type f')
 assert _evaluate(t,bad)[0]<1

