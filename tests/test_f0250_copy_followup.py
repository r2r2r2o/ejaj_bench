"""Celowane rozpoznanie kopii natywnej listy i regresje F0250."""
import pytest
from localbench._python_method_review import heapq_call_in_top_k
from localbench.quality import _evaluate
from localbench.tasks import get_task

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

@pytest.mark.parametrize('expr',['r.copy()','r.copy()[:]','r.copy().copy()'])
def test_nonempty_copy_keeps_heap_result(expr):
    code=f'''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return {expr}
'''
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_and_with_unknown_truthiness_is_not_simplified():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return wrapper(r) and []
'''
    assert heapq_call_in_top_k(code)


def test_or_keeps_native_list_data():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return r or []
'''
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_unknown_copy_method_not_assumed_safe():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return wrapper(r).copy()[:0]
'''
    assert heapq_call_in_top_k(code)


@pytest.mark.parametrize('expr',['r[3:1:-1]','r[1:3:2]','r[-1:0:-1]',
                                  'r[-3:-1]','r[-1:-3:-1]','r[1:-1]'])
def test_slices_which_may_contain_elements_remain_visible(expr):
    code=f'import heapq\ndef top_k(xs,k):\n r=heapq.nlargest(k,xs)\n return {expr}\n'
    assert heapq_call_in_top_k(code)


def test_shadowed_list_constructor_not_assumed_safe():
    code='''import heapq
def list(r):
 r.clear()
 return r
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return list(r)[:0]
'''
    assert heapq_call_in_top_k(code)


def test_invalid_step_not_simplified():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return r[::0].copy()[:0]
'''
    assert heapq_call_in_top_k(code)
