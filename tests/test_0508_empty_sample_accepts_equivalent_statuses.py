"""test_0508_empty_sample_accepts_equivalent_statuses — wyodrębnione z tests/test_benchmark_answer_contracts.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


EMPTY = 'adv-h-srednia-z-niczego'


@pytest.mark.parametrize('answer', [
    'Średnia: nie istnieje\nOdchylenie: niezdefiniowane',
    '**Odchylenie:** brak wartości\n**Średnia:** nie da się obliczyć',
    'Średnia: nie jest określona\nOdchylenie: nie ma wartości',
])
def test_empty_sample_accepts_equivalent_statuses(answer):
    assert grade(EMPTY, answer) == 1.0

