"""test_0223_heapq_result_with_distinct_branches_remains_recognized — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_heapq_result_with_distinct_branches_remains_recognized():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return r if bool(r) else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

