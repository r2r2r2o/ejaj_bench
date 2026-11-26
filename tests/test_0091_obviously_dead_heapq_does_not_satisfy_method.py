"""test_0091_obviously_dead_heapq_does_not_satisfy_method — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize('code',[
 'import heapq\ndef top_k(xs,k):\n if False: heapq.nlargest(k,xs)\n return sorted(xs,reverse=True)[:k]',
 'import heapq\ndef top_k(xs,k):\n return sorted(xs,reverse=True)[:k]\n heapq.nlargest(k,xs)',
 'import heapq\ndef top_k(xs,k):\n def unused(): return heapq.nlargest(k,xs)\n return sorted(xs,reverse=True)[:k]',
 'import heapq\ndef top_k(xs,k):\n while False: heapq.nlargest(k,xs)\n return sorted(xs,reverse=True)[:k]',
])
def test_obviously_dead_heapq_does_not_satisfy_method(code):
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

