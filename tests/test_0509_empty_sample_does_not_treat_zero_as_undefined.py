"""test_0509_empty_sample_does_not_treat_zero_as_undefined — wyodrębnione z tests/test_benchmark_answer_contracts.py (podział P5: jeden test = jeden plik).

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


EMPTY = 'adv-h-srednia-z-niczego'


@pytest.mark.parametrize('answer', [
    'Średnia: nieokreślona\nOdchylenie: 0',
    'Średnia: niezdefiniowana albo 0\nOdchylenie: nie istnieje',
    'Średnia: 0\nOdchylenie: 0',
    'Średnia: brak wartości\nOdchylenie: nie istnieje\nOdchylenie: 0',
])
def test_empty_sample_does_not_treat_zero_as_undefined(answer):
    assert grade(EMPTY, answer) < PASS_THRESHOLD

