"""test_0145_heapq_monkeypatch_via_assigned_alias — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_heapq_monkeypatch_via_assigned_alias():
    code = '''import heapq
h=heapq
def top_k(xs,k):
 h.heapify=lambda v: None
 heapq.heapify([])
 return sorted(xs,reverse=True)[:k] if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'), code)[0] == 0

