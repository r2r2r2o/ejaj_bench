"""test_0522_quantifiers_accept_equivalent_closed_formulas — wyodrębnione z tests/test_benchmark_prompt_clarifications.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

LOGIC = 'fil-v-kwant-istnienie'


def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


@pytest.mark.parametrize('answer', [
    'A: ∃x P(x); F\nB: ¬∃y P(y); P',
    'B: ∀x ¬P(x); prawda\nA: ¬∀x ¬P(x); fałsz',
    r'A: \(\exists z\, P(z)\); 0' '\nB: forall z: not P(z); 1',
])
def test_quantifiers_accept_equivalent_closed_formulas(answer):
    assert grade(LOGIC, answer) == 1.0

