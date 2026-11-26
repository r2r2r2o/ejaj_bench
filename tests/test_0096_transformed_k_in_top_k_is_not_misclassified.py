"""test_0096_transformed_k_in_top_k_is_not_misclassified — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k

def test_transformed_k_in_top_k_is_not_misclassified():
    code='import heapq\ndef top_k(xs,k):\n k=-k\n if k<0: return heapq.nlargest(-k,xs)\n return []'
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

