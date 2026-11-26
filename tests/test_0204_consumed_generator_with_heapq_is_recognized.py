"""test_0204_consumed_generator_with_heapq_is_recognized — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_consumed_generator_with_heapq_is_recognized():
    code='''import heapq
def helper(xs,k):
 yield from heapq.nlargest(k,xs)
def top_k(xs,k): return list(helper(xs,k)) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

