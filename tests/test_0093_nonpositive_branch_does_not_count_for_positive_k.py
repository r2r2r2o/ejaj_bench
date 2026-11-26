"""test_0093_nonpositive_branch_does_not_count_for_positive_k — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_nonpositive_branch_does_not_count_for_positive_k():
    code='import heapq\ndef top_k(xs,k):\n if k<0: heapq.nlargest(k,xs)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

