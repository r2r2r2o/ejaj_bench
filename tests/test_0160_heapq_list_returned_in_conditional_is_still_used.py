"""test_0160_heapq_list_returned_in_conditional_is_still_used — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_heapq_list_returned_in_conditional_is_still_used():
    code='''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 return r if r else r'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

