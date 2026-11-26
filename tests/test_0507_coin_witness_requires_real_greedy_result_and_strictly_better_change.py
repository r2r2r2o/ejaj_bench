"""test_0507_coin_witness_requires_real_greedy_result_and_strictly_better_change — wyodrębnione z tests/test_benchmark_answer_contracts.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


COINS = 'algorytmika-h-zachlanne-nie-optymalne'


@pytest.mark.parametrize('answer', [
    'Kwota: 6\nZachłannie: 3+3\nLepiej: 4+1+1',
    'Kwota: 6\nZachłannie: 4+1+1\nLepiej: 5+1',
    'Kwota: 6\nZachłannie: 4+1+1\nLepiej: 3',
    'Kwota: 8\nZachłannie: 4+4\nLepiej: 4+4',
    'Kwota: 6\nZachłannie: 4+1+1\nLepiej: 3+3\nLepiej: 5+1',
])
def test_coin_witness_requires_real_greedy_result_and_strictly_better_change(answer):
    assert grade(COINS, answer) < PASS_THRESHOLD

