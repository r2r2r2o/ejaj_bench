"""test_1375_systemd_known_failing_prestart_not_full_credit — wyodrębnione z tests/test_shard07_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_systemd_known_failing_prestart_not_full_credit():
    task=get_task('linux-systemd')
    answer=task.solution.replace('ExecStart=', 'ExecStartPre=/bin/false\nExecStart=')
    assert _evaluate(task,answer)[0] < PASS_THRESHOLD
    ignored=task.solution.replace('ExecStart=', 'ExecStartPre=-/bin/false\nExecStart=')
    assert _evaluate(task,ignored)[0]==1

