"""test_1430_wrong_error_branch_is_not_success — wyodrębnione z tests/test_shard08_cmd_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_wrong_error_branch_is_not_success():
 task=get_task('cmd-zmienne')
 wrong=task.solution.replace(':failure\nif exist',':failure\nexit /b 0\nif exist')
 assert _evaluate(task,wrong)[0]<1

