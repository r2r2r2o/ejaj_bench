"""test_0182_global_declaration_does_not_resolve_to_enclosing_helper — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_global_declaration_does_not_resolve_to_enclosing_helper():
    code='''import heapq
helper=lambda xs,k: sorted(xs,reverse=True)[:k] if k>0 else []
def top_k(xs,k):
 def helper(xs,k): return heapq.nlargest(k,xs) if k>0 else []
 def inner(xs,k):
  global helper
  return helper(xs,k)
 return inner(xs,k)'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

