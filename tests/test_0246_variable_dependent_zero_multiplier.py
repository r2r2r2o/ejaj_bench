"""test_0246_variable_dependent_zero_multiplier — wyodrębnione z tests/test_audit_heapq_residual_v70.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.xfail(strict=True, reason='wyrażenia zależne od zmiennych nie są analizowane (v70: tylko stałe)')
def test_variable_dependent_zero_multiplier():
    code='''import heapq
def top_k(xs,k):
 h=heapq.nlargest(k,xs)
 out=sorted(xs,reverse=True)[:max(k,0)]
 return out+h*(k-k)
'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

