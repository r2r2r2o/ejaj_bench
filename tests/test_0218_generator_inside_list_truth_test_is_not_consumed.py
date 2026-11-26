"""test_0218_generator_inside_list_truth_test_is_not_consumed — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_generator_inside_list_truth_test_is_not_consumed():
    code='''import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def top_k(xs,k):
 g=helper(xs,k)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if bool([g]) else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

