"""test_0152_uncalled_startup_helper_does_not_reject_direct_import — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_uncalled_startup_helper_does_not_reject_direct_import():
    code='''import heapq
def unused(): heapq.nlargest=lambda k,x: []
from heapq import nlargest
def top_k(xs,k): return nlargest(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

