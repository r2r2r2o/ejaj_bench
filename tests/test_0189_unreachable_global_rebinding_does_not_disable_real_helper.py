"""test_0189_unreachable_global_rebinding_does_not_disable_real_helper — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_unreachable_global_rebinding_does_not_disable_real_helper():
    code='''import heapq
def helper(xs,k): return heapq.nlargest(k,xs) if k>0 else []
def unused():
 global helper
 helper=lambda xs,k: []
def top_k(xs,k): return helper(xs,k)'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

