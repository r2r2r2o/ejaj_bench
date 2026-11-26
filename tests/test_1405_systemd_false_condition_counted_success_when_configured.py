"""test_1405_systemd_false_condition_counted_success_when_configured — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('success',['1','FAILURE'])
def test_systemd_false_condition_counted_success_when_configured(success):
    task=get_task('linux-systemd')
    answer=task.solution.replace('ExecStart=', f'SuccessExitStatus={success}\nExecCondition=/bin/false\nExecStart=')
    score,detail=_evaluate(task,answer)
    assert score==1,detail

