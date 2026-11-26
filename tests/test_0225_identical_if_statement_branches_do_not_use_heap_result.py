"""test_0225_identical_if_statement_branches_do_not_use_heap_result — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize('condition',['r','not r','bool(r)','len(r)','r is None','(r or not r)','[r]'])
def test_identical_if_statement_branches_do_not_use_heap_result(condition):
    code=f'''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 if {condition}:
  return sorted(xs,reverse=True)[:max(k,0)]
 else:
  return sorted(xs,reverse=True)[:max(k,0)]
'''
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

