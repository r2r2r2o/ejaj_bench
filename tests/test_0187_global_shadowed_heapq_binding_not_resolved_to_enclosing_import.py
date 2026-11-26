"""test_0187_global_shadowed_heapq_binding_not_resolved_to_enclosing_import — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_global_shadowed_heapq_binding_not_resolved_to_enclosing_import():
    code='''import heapq as h
h=object()
def top_k(xs,k):
 import heapq as h
 def helper():
  global h
  h.__class__
  return sorted(xs,reverse=True)[:k] if k>0 else []
 return helper()'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

