"""test_0230_identical_expression_branches_ignore_safe_length_comparison — wyodrębnione z tests/test_audit_heapq_native_length.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize('condition', ['len(r)>=0', '0<=len(r)', 'len(r)<0', '0>len(r)', 'len(r)==3', '3!=len(r)'])
def test_identical_expression_branches_ignore_safe_length_comparison(condition):
    code=f'''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 out=sorted(xs,reverse=True)[:max(k,0)]
 return out if {condition} else out
'''
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

