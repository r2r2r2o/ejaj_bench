"""test_0102_heapq_condition_with_return_still_counts — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_heapq_condition_with_return_still_counts():
    code='import heapq\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n if result: return result\n return []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

