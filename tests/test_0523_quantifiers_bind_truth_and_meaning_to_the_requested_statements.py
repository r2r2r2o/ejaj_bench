"""test_0523_quantifiers_bind_truth_and_meaning_to_the_requested_statements — wyodrębnione z tests/test_benchmark_prompt_clarifications.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

LOGIC = 'fil-v-kwant-istnienie'


def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


@pytest.mark.parametrize('wrong', [
    'A: ∃x P(x); P\nB: ∀x ¬P(x); F',
    'A: ∃x P(y); F\nB: ¬∃x P(x); P',
    'A: ∃x P(x); F\nB: ∃x ¬P(x); P',
    'A: ∃x P(x); F\nB: ∀x ¬P(x); P\nB: ∃x ¬P(x); P',
])
def test_quantifiers_bind_truth_and_meaning_to_the_requested_statements(wrong):
    assert grade(LOGIC, wrong) < PASS_THRESHOLD

