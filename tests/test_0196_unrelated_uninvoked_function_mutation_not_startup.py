"""test_0196_unrelated_uninvoked_function_mutation_not_startup — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_unrelated_uninvoked_function_mutation_not_startup():
    code='''import heapq
def unrelated(): heapq.nlargest=lambda k,x: []
def top_k(xs,k): return heapq.nlargest(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

