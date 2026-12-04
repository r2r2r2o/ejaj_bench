"""test_1751_wrong_rounding_rejected — wyodrębnione z tests/test_shard09_f0431_bayes_rounding.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

KEY = 'prob-bayes-test'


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
    'Odpowiedź: 16,7%',
    'P(chora|+) = 16,7',
    'P(chora|+) = 16,65%',
    'P(chora|+) = 16,66%',
    'P(chora|+) = 0016.7001%',
    'P(chora|+) = 16,74%',
    'P(+|chora) = 16,7%',
    'P(chora|+) = 99%; czułość wynosi 16,7%',
    'P(chora|+) = 16,7%\nP(chora|+) = 99%',
])
def test_wrong_rounding_rejected(answer):
    task = get_task(KEY)
    assert task is not None
    assert _evaluate(task, answer)[0] == 0.0

