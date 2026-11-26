"""test_0221_shadowed_bool_of_literal_container_can_consume_generator — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k

def test_shadowed_bool_of_literal_container_can_consume_generator():
    code="""import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def bool(seq): return next(seq[0])
def top_k(xs,k):
 g=helper(xs,k)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if bool([g]) else out"""
    assert heapq_call_in_top_k(code)

