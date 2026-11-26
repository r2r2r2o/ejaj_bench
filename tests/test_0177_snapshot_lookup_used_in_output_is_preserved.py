"""test_0177_snapshot_lookup_used_in_output_is_preserved — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_snapshot_lookup_used_in_output_is_preserved():
    code='''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 snap=locals()
 out=snap["r"]
 return out if r else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

