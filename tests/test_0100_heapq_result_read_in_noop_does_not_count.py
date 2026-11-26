"""test_0100_heapq_result_read_in_noop_does_not_count — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_heapq_result_read_in_noop_does_not_count():
    code='import heapq\ndef top_k(xs,k):\n unused=heapq.nlargest(k,xs)\n if unused: pass\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

