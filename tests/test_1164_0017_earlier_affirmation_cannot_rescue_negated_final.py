"""test_1164_0017_earlier_affirmation_cannot_rescue_negated_final — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,number,wrong', [
    ('basic-dodawanie', 43, 44),
])
def test_0017_earlier_affirmation_cannot_rescue_negated_final(key, number, wrong):
    task = get_task(key)
    assert _evaluate(task, f'Wstępnie {number}. Wynik: nie {number}, lecz {wrong}.')[0] == 0
    assert _evaluate(task, f'Wstępnie {wrong}. Wynik: nie {wrong}, lecz {number}.')[0] >= 0.75
    assert _evaluate(task, task.solution)[0] == 1


def test_price_final_answer_needs_currency_and_cannot_rely_on_retracted_value():
    task = get_task('mat-procent-odwrotny')
    assert task is not None
    assert _evaluate(task, 'Cena: 80 zł. Wynik: nie 80, lecz 75 zł.')[0] == 0
    assert _evaluate(task, 'Wstępnie 75 zł. Cena: 80 zł.')[0] == 1

