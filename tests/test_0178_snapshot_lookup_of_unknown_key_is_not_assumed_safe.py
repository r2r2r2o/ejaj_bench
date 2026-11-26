"""test_0178_snapshot_lookup_of_unknown_key_is_not_assumed_safe — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k

def test_snapshot_lookup_of_unknown_key_is_not_assumed_safe():
    code='''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 snap=locals()
 snap["absent"]
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if r else out'''
    assert heapq_call_in_top_k(code)

