"""test_0140_rebound_heapq_alias_is_not_a_method_use — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize('code',[
 '''import heapq as h
class Fake:
 def heapify(self,v): pass
def top_k(xs,k):
 h=Fake()
 h.heapify([])
 return sorted(xs,reverse=True)[:k] if k>0 else []''',
 '''import heapq as h
class Fake:
 def heapify(self,v): pass
h=Fake()
def top_k(xs,k):
 h.heapify([])
 return sorted(xs,reverse=True)[:k] if k>0 else []''',
 '''from heapq import nlargest as nl
nl=lambda k,x: sorted(x,reverse=True)[:k]
def top_k(xs,k): return nl(k,xs) if k>0 else []''',
 '''import heapq as h
def top_k(xs,k):
 h.heapify=lambda v: None
 h.heapify([])
 return sorted(xs,reverse=True)[:k] if k>0 else []''',
])
def test_rebound_heapq_alias_is_not_a_method_use(code):
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

