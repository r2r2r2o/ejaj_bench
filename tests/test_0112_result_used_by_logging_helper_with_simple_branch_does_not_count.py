"""test_0112_result_used_by_logging_helper_with_simple_branch_does_not_count — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_result_used_by_logging_helper_with_simple_branch_does_not_count():
    code='import heapq\ndef report(v):\n if v: print("log")\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n report(result)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

