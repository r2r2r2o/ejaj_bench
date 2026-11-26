"""test_0226_distinct_if_statement_branches_keep_heap_result_use — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k

def test_distinct_if_statement_branches_keep_heap_result_use():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 if r:
  return r
 else:
  return []
'''
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

