import pytest

from localbench.quality import _evaluate
from localbench.tasks import build_user_prompt, get_task
from localbench.v3.reference import reference_solution


@pytest.mark.parametrize(('answer', 'expected'), [
    ('x1=3, x2=2', 0.0),
    ('x1=-2, x2=-3', 0.0),
    ('x1=2, x2=3. Ostatecznie: x1=-3, x2=-2.', 0.0),
    ('x1=2, x2=3; x2=4', 0.0),
    ('x1=2.7, x2=3.4', 0.0),
    ('x1=2, x2=4', 0.3),
    ('x1=2.0, x2=3.0', 1.0),
    ('`x1=2,00, x2=3,00`', 1.0),
    ('x₁ = 4/2; x₂ = 9/3', 1.0),
])
def test_quadratic_binds_signed_values_to_requested_fields(answer, expected):
    task = get_task('mat-rownanie')
    assert task is not None
    score, detail = _evaluate(task, answer)
    assert score == expected, detail


def test_quadratic_reference_follows_the_unambiguous_output_contract():
    task = get_task('mat-rownanie')
    assert task is not None
    reference = reference_solution(task)
    assert reference == 'x1=2, x2=3'
    assert _evaluate(task, reference)[0] == 1.0
    assert _evaluate(task, build_user_prompt(task))[0] == 0.0
