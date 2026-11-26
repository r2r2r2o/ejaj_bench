"""test_0239_nonzero_slice_step_is_not_simplified — wyodrębnione z tests/test_audit_heapq_native_length.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k

def test_nonzero_slice_step_is_not_simplified():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return r[:0:step]
'''
    assert heapq_call_in_top_k(code)

