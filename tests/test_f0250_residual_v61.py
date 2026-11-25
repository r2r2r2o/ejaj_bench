"""Regresja poprawionego pustego wycinka kopii listy heapq."""
from localbench.quality import _evaluate
from localbench.tasks import get_task


def test_empty_slice_of_copy_does_not_use_heap_result():
    code='''import heapq
def top_k(xs,k):
 h=heapq.nlargest(k,xs)
 out=sorted(xs,reverse=True)[:max(k,0)]
 return out+h.copy()[:0]
'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0
