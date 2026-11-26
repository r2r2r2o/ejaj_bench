"""test_0224_shadowed_builtin_condition_may_have_side_effects — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize('name',['bool','len'])
def test_shadowed_builtin_condition_may_have_side_effects(name):
    code=f'''import heapq
def {name}(r):
 r.reverse()
 return 1
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 {name}(r)
 return r'''
    assert heapq_call_in_top_k(code)

