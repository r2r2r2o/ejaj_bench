"""test_1182_0128_pair_sum_linear_copy_stays_accepted — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0128_pair_sum_linear_copy_stays_accepted():
    task = get_task('kod-zlozonosc')
    code = '''def pair_sum(nums, target):
    seen = set()
    for item in list(nums):
        if target - item in seen:
            return True
        seen.add(item)
    return False
'''
    assert _evaluate(task, code)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1

