"""test_0162_reflection_disables_identical_branches_simplification — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k

def test_reflection_disables_identical_branches_simplification():
    code='''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 out=locals()['r']
 return out if r else out'''
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

