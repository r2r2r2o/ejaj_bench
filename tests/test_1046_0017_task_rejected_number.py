"""test_1046_0017_task_rejected_number — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,bad,good', [
    ('basic-dodawanie', 'Wynik: nie 43, lecz 44.', 'Wynik: 43.'),
    ('mat-suma-gaussa', 'Suma: nie 5050, lecz 5000.', 'Suma: 5050.'),
    ('mat-dzialania', 'Wynik: nie 413, lecz 414.', 'Wynik: 413.'),
])
def test_0017_task_rejected_number(key, bad, good):
    task = get_task(key)
    assert _evaluate(task, bad)[0] == 0
    assert _evaluate(task, good)[0] > 0

