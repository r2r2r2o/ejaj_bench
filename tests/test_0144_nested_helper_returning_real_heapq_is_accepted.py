"""test_0144_nested_helper_returning_real_heapq_is_accepted — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_nested_helper_returning_real_heapq_is_accepted():
    code = '''import heapq
def top_k(xs,k):
 def helper(): return heapq.nlargest(k,xs)
 return helper() if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'), code)[0] == 1

