"""test_1750_correct_rounding_accepted — wyodrębnione z tests/test_shard09_f0431_bayes_rounding.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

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

