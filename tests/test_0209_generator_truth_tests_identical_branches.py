"""test_0209_generator_truth_tests_identical_branches — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('test',['not g','not not g','not bool(g)','bool(g)'])
def test_generator_truth_tests_identical_branches(test):
    code=f"""import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def top_k(xs,k):
 g=helper(xs,k)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if {test} else out"""
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

