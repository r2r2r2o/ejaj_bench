"""test_1310_untrusted_very_long_integer_does_not_crash_domain_guard — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_untrusted_very_long_integer_does_not_crash_domain_guard():
    task=get_task('prob-h-oczekiwana-liczba-prob')
    score,detail=_evaluate(task,task.solution+' Mediana wynosi '+('9'*5000)+'.')
    assert score < PASS_THRESHOLD, detail

