"""test_0095_helper_condition_with_transformed_argument_remains_visible — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k

def test_helper_condition_with_transformed_argument_remains_visible():
    code='import heapq\ndef helper(xs,k):\n if k<0: return heapq.nlargest(-k,xs)\n return []\ndef top_k(xs,k): return helper(xs,-k) if k>0 else []'
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

