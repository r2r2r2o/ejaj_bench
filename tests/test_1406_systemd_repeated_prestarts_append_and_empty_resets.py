"""test_1406_systemd_repeated_prestarts_append_and_empty_resets — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_systemd_repeated_prestarts_append_and_empty_resets():
    task=get_task('linux-systemd')
    good=task.solution.replace('ExecStart=', 'ExecStartPre=/bin/true\nExecStartPre=/bin/true\nExecStart=')
    score,detail=_evaluate(task,good)
    assert score==1,detail
    bad=task.solution.replace('ExecStart=', 'ExecStartPre=/bin/false\nExecStartPre=/bin/true\nExecStart=')
    score,detail=_evaluate(task,bad)
    assert score < PASS_THRESHOLD, detail
    reset=task.solution.replace('ExecStart=', 'ExecStartPre=/bin/false\nExecStartPre=\nExecStartPre=/bin/true\nExecStart=')
    score,detail=_evaluate(task,reset)
    assert score==1,detail

