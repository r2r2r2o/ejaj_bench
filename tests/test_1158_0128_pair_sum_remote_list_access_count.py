"""test_1158_0128_pair_sum_remote_list_access_count — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0128_pair_sum_remote_list_access_count():
    task = get_task('kod-zlozonosc')
    quadratic = 'def pair_sum(nums, target):\n    return any(nums[i]+nums[j]==target for i in range(len(nums)) for j in range(i+1,len(nums)))'
    assert _evaluate(task, quadratic)[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    linear = 'def pair_sum(nums,target):\n seen=set()\n for i in range(len(nums)):\n  n=nums[i]\n  if target-n in seen: return True\n  seen.add(n)\n return False'
    assert _evaluate(task, linear)[0] == 1

