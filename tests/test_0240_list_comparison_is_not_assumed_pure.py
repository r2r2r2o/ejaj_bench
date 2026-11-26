"""test_0240_list_comparison_is_not_assumed_pure — wyodrębnione z tests/test_audit_heapq_native_length.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k

def test_list_comparison_is_not_assumed_pure():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return r if r==[object()] else r
'''
    assert heapq_call_in_top_k(code)

