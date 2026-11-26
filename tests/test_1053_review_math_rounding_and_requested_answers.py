"""test_1053_review_math_rounding_and_requested_answers — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,bad,good', [
    ('mat-procent-skladany', '11577.25 zł', '11576.25 zł'),
    ('mat-procent-skladany-lata', 'Kwota: 11578 zł', 'Kwota: 11576 zł'),
    ('mat-procent-punkty', 'p.p.: 2, procent: 25%', 'p.p.: 1, procent: 25%'),
    ('mat-h-pakowanie-zaokraglenie-w-gore', '12 aut', '13 aut.'),
    ('mat-h-spread-walutowy', 'Strata 48,78 zł i 50%', 'Strata wynosi 48,78 zł, czyli 4,88% kwoty początkowej.'),
])
def test_review_math_rounding_and_requested_answers(key, bad, good):
    task = get_task(key)
    assert _evaluate(task, good)[0] == 1
    assert _evaluate(task, bad)[0] < 1
    assert _evaluate(task, task.solution or task.expect)[0] == 1

