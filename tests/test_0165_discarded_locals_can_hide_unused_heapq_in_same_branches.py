"""test_0165_discarded_locals_can_hide_unused_heapq_in_same_branches — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_discarded_locals_can_hide_unused_heapq_in_same_branches():
    code = '''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 locals()
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if r else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

