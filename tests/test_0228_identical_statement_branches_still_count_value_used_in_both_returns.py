"""test_0228_identical_statement_branches_still_count_value_used_in_both_returns — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k

def test_identical_statement_branches_still_count_value_used_in_both_returns():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 if r:
  return r
 else:
  return r
'''
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

