"""test_1432_failed_guard_not_mistaken_for_its_negation — wyodrębnione z tests/test_shard08_cmd_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_failed_guard_not_mistaken_for_its_negation():
 task=get_task('cmd-zmienne')
 wrong=task.solution.replace('if errorlevel 1 goto :failure','if not errorlevel 1 goto :failure')
 assert _evaluate(task,wrong)[0]<1

