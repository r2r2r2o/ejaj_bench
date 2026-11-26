"""test_1179_0017_prob_set_rejected_fraction_and_final_answer — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,fraction,wrong', [
    ('prob-sum-2-kostki', '5/36', '1/2'),
    ('prob-karty-as', '33/221', '1/2'),
    ('prob-iloczyn-trojki', '1/8', '1/2'),
])
def test_0017_prob_set_rejected_fraction_and_final_answer(key, fraction, wrong):
    task = get_task(key)
    assert _evaluate(task, f'Wynik: nie {fraction}, lecz {wrong}.')[0] == 0
    assert _evaluate(task, f'Początkowo {fraction}. Wynik: {wrong}.')[0] == 0
    assert _evaluate(task, f'Początkowo {wrong}. Wynik: {fraction}.')[0] == 1
    assert _evaluate(task, f'Wynik: {fraction}.')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1

