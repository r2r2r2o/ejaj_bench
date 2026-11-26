"""test_0082_unknown_copy_method_not_assumed_safe — wyodrębnione z tests/test_audit_heapq_copy_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k

def test_unknown_copy_method_not_assumed_safe():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return wrapper(r).copy()[:0]
'''
    assert heapq_call_in_top_k(code)

