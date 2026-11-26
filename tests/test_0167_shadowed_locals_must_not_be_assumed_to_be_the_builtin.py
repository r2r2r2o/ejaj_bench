"""test_0167_shadowed_locals_must_not_be_assumed_to_be_the_builtin — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k

def test_shadowed_locals_must_not_be_assumed_to_be_the_builtin():
    code='''import heapq as h
def locals(): return {}
def top_k(xs,k):
 r=h.nlargest(k,xs)
 locals()
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if r else out'''
    assert heapq_call_in_top_k(code)

