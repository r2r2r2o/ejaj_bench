"""test_0171_shadowed_dictionary_builtin_is_not_simplified — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize('builtin',['locals','globals','vars'])
def test_shadowed_dictionary_builtin_is_not_simplified(builtin):
    code=f'''import heapq as h
def {builtin}(): return {{}}
def top_k(xs,k):
 r=h.nlargest(k,xs)
 {builtin}()
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if r else out'''
    assert heapq_call_in_top_k(code)

