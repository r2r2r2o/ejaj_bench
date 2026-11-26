"""test_0243_multiplication_by_zero_does_not_use_heap_result — wyodrębnione z tests/test_audit_heapq_residual_v60.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_multiplication_by_zero_does_not_use_heap_result():
    code='''import heapq
def top_k(xs,k):
 h=heapq.nlargest(k,xs)
 out=sorted(xs,reverse=True)[:max(k,0)]
 return out+h*0
'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

