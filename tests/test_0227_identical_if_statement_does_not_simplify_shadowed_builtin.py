"""test_0227_identical_if_statement_does_not_simplify_shadowed_builtin — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k

def test_identical_if_statement_does_not_simplify_shadowed_builtin():
    code='''import heapq
def top_k(xs,k):
 bool=lambda v: v
 r=heapq.nlargest(k,xs)
 if bool(r):
  return sorted(xs,reverse=True)[:max(k,0)]
 else:
  return sorted(xs,reverse=True)[:max(k,0)]
'''
    assert heapq_call_in_top_k(code)

