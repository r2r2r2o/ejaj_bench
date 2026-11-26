"""test_0222_heapq_result_in_safe_condition_with_identical_branches_does_not_contribute — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('condition',[
 'r is r','r is not None','r is not False','bool([r])','len([r])',
 'bool(r)', 'len(r)', 'not (r is None)', 'r or not r',
])
def test_heapq_result_in_safe_condition_with_identical_branches_does_not_contribute(condition):
    code=f'''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if {condition} else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

