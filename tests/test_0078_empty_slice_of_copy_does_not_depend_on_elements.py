"""test_0078_empty_slice_of_copy_does_not_depend_on_elements — wyodrębnione z tests/test_audit_heapq_copy_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize('expr',['r.copy()[:0]','r[:].copy()[1:1]','r.copy().copy()[0:0]',
                                  'list(r)[:0]','r.copy()*0','0*list(r)','r.copy()[2:0]',
                                  'r[3:1:2]','r.copy()[0:3:-1]','r[1:1:-2]',
                                  'r[-1:-3]','r.copy()[-3:-1:-1]','r[-2:-2:-2]',
                                  'r[-25:0:3]','r.copy()[2:-1:-1]','r*-1','-2*list(r)'])
def test_empty_slice_of_copy_does_not_depend_on_elements(expr):
    code=f'''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 out=sorted(xs,reverse=True)[:max(k,0)]
 return out+{expr}
'''
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

