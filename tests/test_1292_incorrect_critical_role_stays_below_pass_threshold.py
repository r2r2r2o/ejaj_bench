"""test_1292_incorrect_critical_role_stays_below_pass_threshold — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_incorrect_critical_role_stays_below_pass_threshold():
    from localbench.scoring import PASS_THRESHOLD
    task=get_task('linux-ps-stdout')
    bad=task.solution.replace('kieruje stderr tam, gdzie obecnie stdout', 'kieruje stdout do stderr')
    assert _evaluate(task,bad)[0] < PASS_THRESHOLD
    task=get_task('linux-systemd')
    assert _evaluate(task,task.solution.replace('User=app','User=root'))[0] < PASS_THRESHOLD

