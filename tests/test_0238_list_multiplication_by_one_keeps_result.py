"""test_0238_list_multiplication_by_one_keeps_result — wyodrębnione z tests/test_audit_heapq_native_length.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k

def test_list_multiplication_by_one_keeps_result():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return r*1
'''
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

