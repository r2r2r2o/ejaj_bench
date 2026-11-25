"""Regresja F0431: grader Bayesa wymaga poprawnego zaokrąglenia do 0,1.

Prawda 16,666…% → 16,7. Dawny predykat `16\\d*` zaliczał 16,0%, 16%
i 16,6%. Akceptowane są tokeny procentowe (lub etykieta P(chora|+))
z przedziału zaokrągleń [16,65, 16,75).
"""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'prob-bayes-test'

@pytest.mark.parametrize('answer', [
    'P(chora|+) = 16,7%',
    'Odpowiedź: 16,7%',
    '16,65%',
    '16,74%',
    '16,70%',
    'P(chora|+) = 16,7',
])
def test_correct_rounding_accepted(answer):
    assert _evaluate(get_task(KEY), answer)[0] == 1.0


@pytest.mark.parametrize('answer', [
    'Odpowiedź: 16,0%',
    'Odpowiedź: 16%',
    'Odpowiedź: 16,6%',
    'Odpowiedź: 16,64%',
    'Odpowiedź: 16,75%',
    'Odpowiedź: 160%',
    'Odpowiedź: 216%',
    'Odpowiedź: 17%',
    'Odpowiedź: 1/6',
    'Odpowiedź: nie 16,7%',
    '16,7',
])
def test_wrong_rounding_rejected(answer):
    assert _evaluate(get_task(KEY), answer)[0] == 0.0
