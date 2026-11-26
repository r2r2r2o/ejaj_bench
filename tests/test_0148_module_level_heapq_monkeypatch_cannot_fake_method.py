"""test_0148_module_level_heapq_monkeypatch_cannot_fake_method — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize('code',[
'''import heapq
h=heapq
h.heapify=lambda x: None
def top_k(xs,k):
 heapq.heapify([])
 return sorted(xs,reverse=True)[:k] if k>0 else []''',
'''import heapq
heapq.nlargest=lambda k,x: sorted(x,reverse=True)[:k]
from heapq import nlargest
def top_k(xs,k): return nlargest(k,xs) if k>0 else []''',
])
def test_module_level_heapq_monkeypatch_cannot_fake_method(code):
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0] == 0

