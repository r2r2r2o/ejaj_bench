"""test_0217_shadowed_str_may_consume_generator_conservatively — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k

def test_shadowed_str_may_consume_generator_conservatively():
    code="""import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def str(g): return next(g)
def top_k(xs,k):
 g=helper(xs,k)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if str(g) else out"""
    assert heapq_call_in_top_k(code)

