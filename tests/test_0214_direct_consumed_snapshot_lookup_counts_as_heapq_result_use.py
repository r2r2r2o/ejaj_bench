"""test_0214_direct_consumed_snapshot_lookup_counts_as_heapq_result_use — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('builtin',['locals','vars'])
def test_direct_consumed_snapshot_lookup_counts_as_heapq_result_use(builtin):
    code=f'''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return {builtin}()['r'] if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

