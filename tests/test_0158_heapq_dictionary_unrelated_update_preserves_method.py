"""test_0158_heapq_dictionary_unrelated_update_preserves_method — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_heapq_dictionary_unrelated_update_preserves_method():
    code='''import heapq as h
def top_k(xs,k):
 h.__dict__.update(unrelated_value=42)
 return h.nlargest(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

