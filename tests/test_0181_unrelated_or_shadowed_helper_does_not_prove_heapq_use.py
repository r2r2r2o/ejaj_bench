"""test_0181_unrelated_or_shadowed_helper_does_not_prove_heapq_use — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('code',[
'''import heapq
def helper(xs,k): return sorted(xs,reverse=True)[:k] if k>0 else []
def top_k(xs,k): return helper(xs,k)
def unrelated():
 def helper(xs,k): return heapq.nlargest(k,xs)
 return helper''',
'''import heapq
def helper(xs,k): return heapq.nlargest(k,xs) if k>0 else []
def top_k(xs,k):
 def helper(xs,k): return sorted(xs,reverse=True)[:k] if k>0 else []
 return helper(xs,k)''',
'''import heapq
def top_k(xs,k): return sorted(xs,reverse=True)[:k] if k>0 else []
def unrelated():
 def top_k(xs,k): return heapq.nlargest(k,xs)
 return top_k''',
])
def test_unrelated_or_shadowed_helper_does_not_prove_heapq_use(code):
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

