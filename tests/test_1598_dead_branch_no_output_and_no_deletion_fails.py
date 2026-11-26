"""test_1598_dead_branch_no_output_and_no_deletion_fails — wyodrębnione z tests/test_shard08_xargs_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_dead_branch_no_output_and_no_deletion_fails():
 t=get_task('cli-xargs')
 a="""if false; then find build -type f -name '*.tmp' -print0 | sort -z | head -n 10 | xargs -0 rm; fi
printf 'nothing done\\n'
"""
 assert _evaluate(t,a)[0]<1

