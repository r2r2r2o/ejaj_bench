"""test_0113_helper_with_return_in_branch_is_not_ignored — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_helper_with_return_in_branch_is_not_ignored():
    code='import heapq\ndef report(v):\n if v: return v\n return []\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n return report(result) if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

