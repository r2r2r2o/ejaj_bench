"""test_1076_0059_missionaries_rule_and_trip_count — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0059_missionaries_rule_and_trip_count():
    task = get_task('log-planowanie-wiezienie')
    assert 'na którym są misjonarze' in task.prompt
    assert '6 w stronę docelową + 5 powrotów' in task.solution
    assert _evaluate(task, task.solution)[0] == 1

