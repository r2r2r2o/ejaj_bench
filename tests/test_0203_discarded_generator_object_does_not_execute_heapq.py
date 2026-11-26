"""test_0203_discarded_generator_object_does_not_execute_heapq — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('stmt',['helper(xs,k)','unused=helper(xs,k)'])
def test_discarded_generator_object_does_not_execute_heapq(stmt):
    code=f'''import heapq
def helper(xs,k):
 yield heapq.nlargest(k,xs)
def top_k(xs,k):
 {stmt}
 return sorted(xs,reverse=True)[:k] if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

