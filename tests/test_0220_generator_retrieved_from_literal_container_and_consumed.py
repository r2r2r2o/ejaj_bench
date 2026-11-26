"""test_0220_generator_retrieved_from_literal_container_and_consumed — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_generator_retrieved_from_literal_container_and_consumed():
    code="""import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def top_k(xs,k):
 g=helper(xs,k)
 return next([g][0]) if k>0 else []"""
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

