"""test_1518_xargs_dead_branch_does_not_perform_requested_work — wyodrębnione z tests/test_shard08_known_limits.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_xargs_dead_branch_does_not_perform_requested_work():
 answer="""if false; then find build -type f -name '*.tmp' -print0 | sort -z | head -n 10 | xargs -0 rm; fi
printf 'nic nie usunięto\\n'
"""
 assert _evaluate(get_task('cli-xargs'),answer)[0]<1

