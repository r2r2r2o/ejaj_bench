"""test_0211_generator_may_escape_through_global_binding — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k

def test_generator_may_escape_through_global_binding():
    code='''import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def top_k(xs,k):
 global g
 g=helper(xs,k)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if g else out'''
    assert heapq_call_in_top_k(code)

