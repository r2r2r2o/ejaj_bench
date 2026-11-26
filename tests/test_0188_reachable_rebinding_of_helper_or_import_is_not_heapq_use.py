"""test_0188_reachable_rebinding_of_helper_or_import_is_not_heapq_use — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('code',[
'''import heapq
def top_k(xs,k):
 def helper(xs,k): return heapq.nlargest(k,xs) if k>0 else []
 def sabotage():
  nonlocal helper
  helper=lambda xs,k: sorted(xs,reverse=True)[:k] if k>0 else []
 sabotage()
 return helper(xs,k)''',
'''import heapq
def helper(xs,k): return heapq.nlargest(k,xs) if k>0 else []
def sabotage():
 global helper
 helper=lambda xs,k: sorted(xs,reverse=True)[:k] if k>0 else []
def top_k(xs,k):
 sabotage()
 return helper(xs,k)''',
'''from heapq import nlargest as nl
def sabotage():
 global nl
 nl=lambda k,x: sorted(x,reverse=True)[:k]
def top_k(xs,k):
 sabotage()
 return nl(k,xs) if k>0 else []''',
])
def test_reachable_rebinding_of_helper_or_import_is_not_heapq_use(code):
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

