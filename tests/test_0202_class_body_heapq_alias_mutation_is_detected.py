"""test_0202_class_body_heapq_alias_mutation_is_detected — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('inner', [False,True])
def test_class_body_heapq_alias_mutation_is_detected(inner):
    class_code='''class C:
 import heapq as h
 h.nlargest=lambda k,x: sorted(x,reverse=True)[:k]'''
    if inner:
        code='import heapq\ndef top_k(xs,k):\n '+class_code.replace('\n','\n ')+'\n return heapq.nlargest(k,xs) if k>0 else []'
    else:
        code='import heapq\n'+class_code+'\ndef top_k(xs,k): return heapq.nlargest(k,xs) if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

