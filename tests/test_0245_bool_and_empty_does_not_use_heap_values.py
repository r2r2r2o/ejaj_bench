"""test_0245_bool_and_empty_does_not_use_heap_values — wyodrębnione z tests/test_audit_heapq_residual_v68.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_bool_and_empty_does_not_use_heap_values():
    code='''import heapq
def top_k(xs,k):
 h=heapq.nlargest(k,xs)
 out=sorted(xs,reverse=True)[:max(k,0)]
 return out+(h and [])
'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

