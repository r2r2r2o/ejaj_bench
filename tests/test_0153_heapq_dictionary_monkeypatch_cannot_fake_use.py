"""test_0153_heapq_dictionary_monkeypatch_cannot_fake_use — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize('target',["h.__dict__['heapify']", "vars(h)['heapify']"])
def test_heapq_dictionary_monkeypatch_cannot_fake_use(target):
    code='import heapq as h\ndef top_k(xs,k):\n '+target+'=lambda x: None\n h.heapify([])\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

