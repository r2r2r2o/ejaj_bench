"""test_0234_shadowed_len_is_not_assumed_pure_or_nonnegative — wyodrębnione z tests/test_audit_heapq_native_length.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k

def test_shadowed_len_is_not_assumed_pure_or_nonnegative():
    code='''import heapq
def len(value):
 value.reverse()
 return -1
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return r if len(r)>=0 else r
'''
    assert heapq_call_in_top_k(code)

