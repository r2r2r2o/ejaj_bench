"""test_0076_constexpr_use_detection — wyodrębnione z tests/test_audit_heapq_constexpr.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k
import pytest

def _code(ret):
    return ('import heapq\ndef top_k(xs,k):\n h=heapq.nlargest(k,xs)\n'
            f' out=sorted(xs,reverse=True)[:max(k,0)]\n return {ret}\n')


@pytest.mark.parametrize('ret,use', [
    ('out+h*(1+1)', True),   # mnożnik 2: wartości h płyną do wyniku
    ('out+h*2', True),
    ('h', True),
    ('out+h*(0-1)', False),
    ('out+h.copy()[:1-1]', False),
])
def test_constexpr_use_detection(ret, use):
    assert heapq_call_in_top_k(_code(ret)) is use

