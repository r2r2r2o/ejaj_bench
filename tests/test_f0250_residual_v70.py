"""Przykład pozostającego ograniczenia F0250 v70; to nie jest zaliczona regresja.

v70 zamknęła stałe wyrażenia arytmetyczne (dawny xfail `h*(0-1)`). Granica
przesunęła się na wyrażenia zależne od zmiennych/wywołań: `k-k` jest
statycznie zerem tylko przy typie int, a `int('0')`/`len([])` wymagają
ewaluacji wywołań. Zamknięcie wymagałoby symbolicznego wykonania lub
śledzenia przepływu w runtime — poza zakresem kontroli statycznej.
"""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

@pytest.mark.xfail(strict=True, reason='wyrażenia zależne od zmiennych nie są analizowane (v70: tylko stałe)')
def test_variable_dependent_zero_multiplier():
    code='''import heapq
def top_k(xs,k):
 h=heapq.nlargest(k,xs)
 out=sorted(xs,reverse=True)[:max(k,0)]
 return out+h*(k-k)
'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0
