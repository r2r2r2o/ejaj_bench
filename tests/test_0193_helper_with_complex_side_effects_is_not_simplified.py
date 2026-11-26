"""test_0193_helper_with_complex_side_effects_is_not_simplified — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k

def test_helper_with_complex_side_effects_is_not_simplified():
    code='''import heapq
state=[]
def helper(xs,k): return heapq.nlargest(k,(state.append(1) or xs))
def top_k(xs,k):
 helper(xs,k)
 return sorted(xs,reverse=True)[:k] if k>0 else []'''
    assert heapq_call_in_top_k(code)

