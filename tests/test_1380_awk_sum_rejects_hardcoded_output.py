"""test_1380_awk_sum_rejects_hardcoded_output — wyodrębnione z tests/test_shard07_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_awk_sum_rejects_hardcoded_output():
    task=get_task('linux-awk-sum')
    assert _evaluate(task,"printf 'SUMA: -4.25\\n'")[0] < PASS_THRESHOLD
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail

