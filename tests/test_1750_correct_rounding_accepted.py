"""test_1750_correct_rounding_accepted — wyodrębnione z tests/test_shard09_f0431_bayes_rounding.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.v3.reference import reference_solution
import pytest

KEY = 'prob-bayes-test'


@pytest.mark.parametrize('answer', [
    'P(chora|+) = 16,7%',
    'P(chora | +)=16.7 %',
    'P(chora|+) = 16,70%',
    'P(chora|+) = 016,7%',
    'P(chora|+) = 0016.700%',
])
def test_correct_rounding_accepted(answer):
    task = get_task(KEY)
    assert task is not None
    assert _evaluate(task, answer)[0] == 1.0


def test_bayes_reference_follows_requested_format():
    task = get_task(KEY)
    assert task is not None
    reference = reference_solution(task)
    assert reference == 'P(chora|+) = 16,7%'
    assert _evaluate(task, reference)[0] == 1.0

