"""test_0077_constexpr_adversarial_folds_fast_and_conservative — wyodrębnione z tests/test_audit_heapq_constexpr.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k
import pytest
import time

def _code(ret):
    return ('import heapq\ndef top_k(xs,k):\n h=heapq.nlargest(k,xs)\n'
            f' out=sorted(xs,reverse=True)[:max(k,0)]\n return {ret}\n')


@pytest.mark.parametrize('ret', [
    'out+h*(2**2**20)',
    'out+h*(10**10**6)',
    'out+h*(1//(2-2))',
    'out+h*(5%(3-3))',
    'out+h*(' + '1+' * 500 + '0)',
])
def test_constexpr_adversarial_folds_fast_and_conservative(ret):
    start = time.monotonic()
    try:
        got = heapq_call_in_top_k(_code(ret))
    except SyntaxError:
        got = True  # odrzucone wcześniej na składni; też bezpieczne
    assert time.monotonic() - start < 5
    assert got is True  # nieznane = liczone jako użycie (konserwatywne)

