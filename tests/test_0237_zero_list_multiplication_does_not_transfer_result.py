"""test_0237_zero_list_multiplication_does_not_transfer_result — wyodrębnione z tests/test_audit_heapq_native_length.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize('expr',['r*0','0*r'])
def test_zero_list_multiplication_does_not_transfer_result(expr):
    code=f'''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return sorted(xs,reverse=True)[:max(k,0)]+{expr}
'''
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

