"""test_0216_builtin_string_conversion_does_not_consume_generator — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_builtin_string_conversion_does_not_consume_generator():
    code='''import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def top_k(xs,k):
 g=helper(xs,k)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if str(g) else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

