"""test_0201_nested_class_body_calls_its_own_mutating_helper — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_nested_class_body_calls_its_own_mutating_helper():
    code='''import heapq
def top_k(xs,k):
 class C:
  def bad(): heapq.nlargest=lambda k,x: sorted(x,reverse=True)[:k]
  bad()
 return heapq.nlargest(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

