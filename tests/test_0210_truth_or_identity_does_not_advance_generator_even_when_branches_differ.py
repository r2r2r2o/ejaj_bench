"""test_0210_truth_or_identity_does_not_advance_generator_even_when_branches_differ — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('test',['g','not g','bool(g)','not bool(g)','g is None','g is not None','None is g','None is not g','g is g','g is not g','g is not False','True is g','g is xs','xs is not g','g == None','g != False','g == g'])
def test_truth_or_identity_does_not_advance_generator_even_when_branches_differ(test):
    code=f'''import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def top_k(xs,k):
 g=helper(xs,k)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 if {test}:
  return out
 return out if not k else sorted(xs,reverse=True)[:k]'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

