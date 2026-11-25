"""Regresja poprzedniego kontrprzykładu z zagnieżdżonym wycinkiem."""
from localbench.quality import _evaluate
from localbench.tasks import get_task


def test_empty_nested_slice_does_not_use_heap_result():
    code='''import heapq
def top_k(xs,k):
 h=heapq.nlargest(k,xs)
 out=sorted(xs,reverse=True)[:max(k,0)]
 return out+h[::2][:0]
'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0
