"""test_0199_unreachable_class_body_does_not_poison_heapq — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_unreachable_class_body_does_not_poison_heapq():
    code='''import heapq
def top_k(xs,k):
 if False:
  class C: heapq.nlargest=lambda k,x: []
 return heapq.nlargest(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

