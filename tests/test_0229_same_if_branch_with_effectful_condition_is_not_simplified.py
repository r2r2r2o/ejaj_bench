"""test_0229_same_if_branch_with_effectful_condition_is_not_simplified — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k

def test_same_if_branch_with_effectful_condition_is_not_simplified():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 if observe(r):
  return sorted(xs,reverse=True)[:max(k,0)]
 else:
  return sorted(xs,reverse=True)[:max(k,0)]
'''
    assert heapq_call_in_top_k(code)

