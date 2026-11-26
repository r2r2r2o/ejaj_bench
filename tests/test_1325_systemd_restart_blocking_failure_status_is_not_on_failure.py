"""test_1325_systemd_restart_blocking_failure_status_is_not_on_failure — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('code',['1','FAILURE'])
def test_systemd_restart_blocking_failure_status_is_not_on_failure(code):
    task=get_task('linux-systemd')
    bad=task.solution.replace('Restart=on-failure',f'Restart=on-failure\nRestartPreventExitStatus={code}')
    score,detail=_evaluate(task,bad)
    assert score < PASS_THRESHOLD, detail
    reset=bad.replace(f'RestartPreventExitStatus={code}',f'RestartPreventExitStatus={code}\nRestartPreventExitStatus=')
    score,detail=_evaluate(task,reset)
    assert score==1,detail

