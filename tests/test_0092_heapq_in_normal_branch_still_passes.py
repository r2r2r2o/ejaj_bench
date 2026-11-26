"""test_0092_heapq_in_normal_branch_still_passes — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k

def test_heapq_in_normal_branch_still_passes():
    code='import heapq\ndef top_k(xs,k):\n if k<=0: return []\n return heapq.nlargest(k,xs)'
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

