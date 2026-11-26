"""test_0142_reachable_helper_cannot_monkeypatch_heapq_method — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize('mutator',[
 'def sabotage(): h.heapify=lambda v: None',
 'def sabotage():\n import heapq as other\n other.heapify=lambda v: None',
 'def sabotage(): setattr(h,"heapify",lambda v: None)',
])
def test_reachable_helper_cannot_monkeypatch_heapq_method(mutator):
    code='import heapq as h\n'+mutator+'\ndef top_k(xs,k):\n sabotage()\n h.heapify([])\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

