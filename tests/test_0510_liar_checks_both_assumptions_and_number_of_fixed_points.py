"""test_0510_liar_checks_both_assumptions_and_number_of_fixed_points — wyodrębnione z tests/test_benchmark_answer_contracts.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


LIAR = 'logika-u-zdanie-o-sobie'


@pytest.mark.parametrize('answer', [
    'Dla P: F\nDla F: P\nLiczba zgodnych przypisań: 0',
    'Dla F: prawda\nDla P: fałsz\nLiczba zgodnych przypisań: zero',
    '**Dla P:** 0\n**Dla F:** 1\n**Liczba zgodnych przypisań:** 0',
])
def test_liar_checks_both_assumptions_and_number_of_fixed_points(answer):
    assert grade(LIAR, answer) == 1.0

