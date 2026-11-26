"""test_0233_tautology_with_heap_result_in_live_branch_keeps_use — wyodrębnione z tests/test_audit_heapq_native_length.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize('condition', ['len(r)>=0', '0<=len(r)', 'len(r)<0', '0>len(r)'])
def test_tautology_with_heap_result_in_live_branch_keeps_use(condition):
    false_side = condition in ('len(r)<0', '0>len(r)')
    body, other = ('[]', 'r') if false_side else ('r', '[]')
    code=f'''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return {body} if {condition} else {other}
'''
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

