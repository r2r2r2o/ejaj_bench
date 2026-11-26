"""test_0231_tautological_length_expression_does_not_use_heap_result — wyodrębnione z tests/test_audit_heapq_native_length.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize(('condition','body','other'), [
    ('len(r)>=0', 'out', '[]'),
    ('0<=len(r)', 'out', '[]'),
    ('len(r)<0', '[]', 'out'),
    ('0>len(r)', '[]', 'out'),
])
def test_tautological_length_expression_does_not_use_heap_result(condition,body,other):
    code=f'''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 out=sorted(xs,reverse=True)[:max(k,0)]
 return {body} if {condition} else {other}
'''
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

