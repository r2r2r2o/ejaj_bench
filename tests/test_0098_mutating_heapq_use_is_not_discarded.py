"""test_0098_mutating_heapq_use_is_not_discarded — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_mutating_heapq_use_is_not_discarded():
    code='import heapq\ndef top_k(xs,k):\n h=[-x for x in xs]\n heapq.heapify(h)\n return [-heapq.heappop(h) for _ in range(min(max(k,0),len(h)))]'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

