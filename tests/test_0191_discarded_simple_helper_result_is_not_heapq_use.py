"""test_0191_discarded_simple_helper_result_is_not_heapq_use — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('stmt',['helper(xs,k)','unused=helper(xs,k)'])
def test_discarded_simple_helper_result_is_not_heapq_use(stmt):
    code=f'''import heapq
def helper(xs,k): return heapq.nlargest(k,xs)
def top_k(xs,k):
 {stmt}
 return sorted(xs,reverse=True)[:k] if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

