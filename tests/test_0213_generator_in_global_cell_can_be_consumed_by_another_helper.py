"""test_0213_generator_in_global_cell_can_be_consumed_by_another_helper — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_generator_in_global_cell_can_be_consumed_by_another_helper():
    code='''import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def use(): return next(g)
def top_k(xs,k):
 global g
 g=helper(xs,k)
 return use() if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

