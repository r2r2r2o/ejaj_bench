"""test_0150_global_direct_import_before_local_unrelated_mutation_is_preserved — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_global_direct_import_before_local_unrelated_mutation_is_preserved():
    code='''from heapq import nlargest as nl
import heapq as h
def top_k(xs,k):
 h.nsmallest=lambda k,x: []
 return nl(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

