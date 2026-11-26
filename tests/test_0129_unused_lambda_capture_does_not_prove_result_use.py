"""test_0129_unused_lambda_capture_does_not_prove_result_use — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_unused_lambda_capture_does_not_prove_result_use():
    code='import heapq\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n unused=lambda: result\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

