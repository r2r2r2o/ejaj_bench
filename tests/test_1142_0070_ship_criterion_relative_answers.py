"""test_1142_0070_ship_criterion_relative_answers — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0070_ship_criterion_relative_answers():
    task = get_task('fil-h-identycznosc')
    assert _evaluate(task, 'Za ten sam statek uznaję pierwszy: stosuję kryterium ciągłości historycznej, a nie tożsamości materiału.')[0] == 1
    assert _evaluate(task, 'Według kryterium materiału drugi statek zachowuje oryginalne deski.')[0] == 1
    assert _evaluate(task, 'Pierwszy statek.')[0] < 2/3
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

