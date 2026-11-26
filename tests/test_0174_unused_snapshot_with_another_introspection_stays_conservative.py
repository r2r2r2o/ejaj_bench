"""test_0174_unused_snapshot_with_another_introspection_stays_conservative — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_unused_snapshot_with_another_introspection_stays_conservative():
    code='''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 unused=locals()
 out=vars()["r"]
 return out if r else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

