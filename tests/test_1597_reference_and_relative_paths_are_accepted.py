"""test_1597_reference_and_relative_paths_are_accepted — wyodrębnione z tests/test_shard08_xargs_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_reference_and_relative_paths_are_accepted():
 t=get_task('cli-xargs')
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.solution.replace('find build','find ./build'))[0]==1

