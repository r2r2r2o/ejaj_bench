"""test_0164_list_tautology_does_not_hide_heapq_in_selected_branch — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_list_tautology_does_not_hide_heapq_in_selected_branch():
    code='''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 return r if (r or not r) else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

