"""test_1181_0128_quadratic_pair_sum_after_copy_is_rejected — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('copy_expr', ['list(nums)', 'nums[:]', 'tuple(nums)'])
def test_0128_quadratic_pair_sum_after_copy_is_rejected(copy_expr):
    task = get_task('kod-zlozonosc')
    code = f'''def pair_sum(nums, target):
    data = {copy_expr}
    return any(data[i] + data[j] == target for i in range(len(data)) for j in range(i+1, len(data)))
'''
    assert _evaluate(task, code)[0] == 0

