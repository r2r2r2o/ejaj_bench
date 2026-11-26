"""test_0212_generator_observed_then_actually_consumed_remains_recognized — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_generator_observed_then_actually_consumed_remains_recognized():
    code='''import heapq
def helper(xs,k): yield from heapq.nlargest(k,xs)
def top_k(xs,k):
 g=helper(xs,k)
 if g is not None:
  return list(g) if k>0 else []
 return []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

