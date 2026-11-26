"""test_0079_nonempty_copy_keeps_heap_result — wyodrębnione z tests/test_audit_heapq_copy_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize('expr',['r.copy()','r.copy()[:]','r.copy().copy()'])
def test_nonempty_copy_keeps_heap_result(expr):
    code=f'''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return {expr}
'''
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

