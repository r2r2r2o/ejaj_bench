"""test_0192_returned_simple_helper_result_is_heapq_use — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_returned_simple_helper_result_is_heapq_use():
    code='''import heapq
def helper(xs,k): return heapq.nlargest(k,xs)
def top_k(xs,k):
 result=helper(xs,k)
 return result if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

