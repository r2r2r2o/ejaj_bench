"""test_0194_helper_with_returned_mutating_heapify_is_not_simplified — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k

def test_helper_with_returned_mutating_heapify_is_not_simplified():
    code='''import heapq
def helper(xs): return heapq.heapify(xs)
def top_k(xs,k):
 data=list(xs)
 helper(data)
 return sorted(data,reverse=True)[:k] if k>0 else []'''
    assert heapq_call_in_top_k(code)

