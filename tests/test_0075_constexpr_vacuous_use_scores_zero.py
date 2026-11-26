"""test_0075_constexpr_vacuous_use_scores_zero — wyodrębnione z tests/test_audit_heapq_constexpr.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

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

