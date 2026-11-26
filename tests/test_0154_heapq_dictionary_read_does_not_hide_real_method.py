"""test_0154_heapq_dictionary_read_does_not_hide_real_method — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_heapq_dictionary_read_does_not_hide_real_method():
    code='''import heapq as h
def top_k(xs,k):
 d=h.__dict__
 return h.nlargest(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

