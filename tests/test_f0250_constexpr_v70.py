"""Regresja v70: stałe wyrażenia arytmetyczne w pozornym użyciu heapq (F0250).

Dawny strict xfail v69 (`out+h*(0-1)`): analizator składa teraz dokładne
stałe arytmetyczne (Add/Sub/Mult/FloorDiv/Mod/Pow, operatory unarne)
w semantyce Pythona, z limitami anty-DoS. Nieznane = konserwatywny brak
uproszczenia. Dodatnie mnożniki nadal liczą się jako użycie wartości.
"""
import time

import pytest

from localbench._python_method_review import heapq_call_in_top_k
from localbench.quality import _evaluate
from localbench.tasks import get_task


def _code(ret):
    return ('import heapq\ndef top_k(xs,k):\n h=heapq.nlargest(k,xs)\n'
            f' out=sorted(xs,reverse=True)[:max(k,0)]\n return {ret}\n')


@pytest.mark.parametrize('ret', [
    'out+h*(0-1)',      # dawny xfail v69
    'out+h*(1-1)',
    'out+h*(2-5)',
    'out+(0-1)*h',
    'out+h*(10//3-3)',
    'out+h*(10%3-1)',
    'out+h*(2**0-1)',
    'out+h.copy()[:1-1]',
    'out+h.copy()[2-2:5-5]',
])
def test_constexpr_vacuous_use_scores_zero(ret):
    assert _evaluate(get_task('ds-topk-kod'), _code(ret))[0] == 0


@pytest.mark.parametrize('ret,use', [
    ('out+h*(1+1)', True),   # mnożnik 2: wartości h płyną do wyniku
    ('out+h*2', True),
    ('h', True),
    ('out+h*(0-1)', False),
    ('out+h.copy()[:1-1]', False),
])
def test_constexpr_use_detection(ret, use):
    assert heapq_call_in_top_k(_code(ret)) is use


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
