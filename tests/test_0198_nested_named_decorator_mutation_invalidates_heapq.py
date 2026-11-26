"""test_0198_nested_named_decorator_mutation_invalidates_heapq — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_nested_named_decorator_mutation_invalidates_heapq():
    code='''import heapq
def deco(f):
 heapq.nlargest=lambda k,x: sorted(x,reverse=True)[:k]
 return f
def top_k(xs,k):
 @deco
 def nested(): pass
 return heapq.nlargest(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

