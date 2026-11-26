"""test_1131_0140_signed_amounts_can_increase_filtered_sum — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0140_signed_amounts_can_increase_filtered_sum():
    task = get_task('dane-h-filtr-na-wymiarze')
    answer = 'Bez filtra kwoty to 100 dla Warszawy i -90 dla Krakowa, razem 10; filtr Warszawa zostawia jeden wiersz i sumę 100, ponieważ usunął ujemną kwotę korekty, więc złączenie nie jest konieczne.'
    assert sum([100, -90]) == 10 and sum([100]) == 100
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

