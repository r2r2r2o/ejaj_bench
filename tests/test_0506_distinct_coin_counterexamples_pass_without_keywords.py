"""test_0506_distinct_coin_counterexamples_pass_without_keywords — wyodrębnione z tests/test_benchmark_answer_contracts.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


COINS = 'algorytmika-h-zachlanne-nie-optymalne'


@pytest.mark.parametrize('answer', [
    'Kwota: 6\nZachłannie: 4+1+1\nLepiej: 3+3',
    'Kwota: 10\nLepiej: 3, 4, 3\nZachłannie: 4, 4, 1, 1',
    'Kwota: 18\nZachłannie: 4+4+4+4+1+1\nLepiej: 4+4+4+3+3',
])
def test_distinct_coin_counterexamples_pass_without_keywords(answer):
    assert grade(COINS, answer) == 1.0

