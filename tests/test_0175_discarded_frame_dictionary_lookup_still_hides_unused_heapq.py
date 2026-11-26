"""test_0175_discarded_frame_dictionary_lookup_still_hides_unused_heapq — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_discarded_frame_dictionary_lookup_still_hides_unused_heapq():
    code='''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 snap=locals()
 snap['r']
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if r else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

