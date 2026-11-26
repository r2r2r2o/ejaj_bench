"""test_0146_real_heapq_with_unrelated_attribute_mutation — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_real_heapq_with_unrelated_attribute_mutation():
    code = '''import heapq
def top_k(xs,k):
 result=heapq.nlargest(k,xs) if k>0 else []
 heapq.foo=0
 return result'''
    assert _evaluate(get_task('ds-topk-kod'), code)[0] == 1

