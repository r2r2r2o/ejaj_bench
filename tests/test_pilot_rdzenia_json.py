import pytest

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.v3.reference import reference_solution


@pytest.mark.parametrize(('answer', 'expected'), [
    ('{"pierwiastek":["żelazo"],"symbol":"Fe"}', 0.0),
    ('{"pierwiastek":"żelazo","symbol":true}', 0.0),
    ('{"pierwiastek":"to nie żelazo, tylko miedź","symbol":"Fe"}', 0.5),
    ('{"pierwiastek":"ironic","symbol":"Fe"}', 0.5),
    ('{"pierwiastek":"żelazo","symbol":"FE"}', 0.5),
    ('{"pierwiastek":"miedź","symbol":"Cu"}', 0.5),
    ('{"pierwiastek":"Fe","symbol":"żelazo"}', 0.0),
    ('{"symbol":"  Z\\u0307ELAZO  ","pierwiastek":" Fe "}', 0.0),
    ('{"pierwiastek":"Fe","symbol":"Iron"}', 0.0),
    ('{"pierwiastek":"Fe","symbol":"Fe"}', 0.5),
    ('{"pierwiastek":"żelazo","symbol":"żelazo"}', 0.5),
    ('{"symbol":"Fe","pierwiastek":"\\u017celazo"}', 1.0),
    ('{"pierwiastek":"Iron","symbol":"Fe"}', 1.0),
])
def test_json_scores_exact_typed_values(answer, expected):
    task = get_task('instr-json')
    assert task is not None
    score, detail = _evaluate(task, answer)
    assert score == expected, detail
    reference = reference_solution(task)
    assert reference is not None
    assert _evaluate(task, reference)[0] == 1.0
