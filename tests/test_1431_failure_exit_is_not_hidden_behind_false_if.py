"""test_1431_failure_exit_is_not_hidden_behind_false_if — wyodrębnione z tests/test_shard08_cmd_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_failure_exit_is_not_hidden_behind_false_if():
 task=get_task('cmd-zmienne')
 wrong=task.solution.replace('exit /b 1\n:failure','exit /b 1\n:failure')
 wrong=wrong.rsplit('exit /b 1',1)[0]+'if 1==0 exit /b 1\nexit /b 0'
 assert _evaluate(task,wrong)[0]<1

