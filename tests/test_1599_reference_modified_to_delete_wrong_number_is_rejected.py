"""test_1599_reference_modified_to_delete_wrong_number_is_rejected — wyodrębnione z tests/test_shard08_xargs_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_reference_modified_to_delete_wrong_number_is_rejected():
 t=get_task('cli-xargs')
 assert _evaluate(t,t.solution.replace('head -z -n 10','head -z -n 9'))[0]<1

