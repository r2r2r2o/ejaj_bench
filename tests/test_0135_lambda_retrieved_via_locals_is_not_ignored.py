"""test_0135_lambda_retrieved_via_locals_is_not_ignored — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k

def test_lambda_retrieved_via_locals_is_not_ignored():
    code='import heapq\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n hidden=lambda: result\n return locals()["hidden"]() if k>0 else []'
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

