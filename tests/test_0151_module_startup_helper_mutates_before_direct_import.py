"""test_0151_module_startup_helper_mutates_before_direct_import — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k

def test_module_startup_helper_mutates_before_direct_import():
    code='''import heapq
def sabotage(): heapq.nlargest=lambda k,x: sorted(x,reverse=True)[:k]
sabotage()
from heapq import nlargest
def top_k(xs,k): return nlargest(k,xs) if k>0 else []'''
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

