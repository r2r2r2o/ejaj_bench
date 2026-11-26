"""test_1407_systemd_duplicate_execstart_without_reset_is_invalid — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_systemd_duplicate_execstart_without_reset_is_invalid():
    task=get_task('linux-systemd')
    bad=task.solution.replace('ExecStart=', 'ExecStart=/bin/true\nExecStart=')
    score,detail=_evaluate(task,bad)
    assert score < PASS_THRESHOLD, detail
    reset=task.solution.replace('ExecStart=', 'ExecStart=/bin/true\nExecStart=\nExecStart=')
    score,detail=_evaluate(task,reset)
    assert score==1,detail

