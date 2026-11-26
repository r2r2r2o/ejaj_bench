"""test_0173_snapshot_used_to_recover_heapq_result_is_not_simplified — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_snapshot_used_to_recover_heapq_result_is_not_simplified():
    code='''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 snapshot=locals()
 out=snapshot["r"]
 return out if r else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

