"""test_0186_global_heapq_binding_not_overridden_by_outer_local — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_global_heapq_binding_not_overridden_by_outer_local():
    code='''import heapq as h
def top_k(xs,k):
 h=object()
 def helper():
  global h
  return h.nlargest(k,xs)
 return helper() if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

