"""F0250: limited native-list length cases, not a general data-flow proof."""
import pytest
from localbench._python_method_review import heapq_call_in_top_k
from localbench.quality import _evaluate
from localbench.tasks import get_task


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


def test_length_dependent_correct_return_is_preserved():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return r if len(r)>0 else []
'''
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


@pytest.mark.parametrize('condition', ['len(r)>=0', '0<=len(r)', 'len(r)<0', '0>len(r)'])
def test_tautology_with_heap_result_in_live_branch_keeps_use(condition):
    false_side = condition in ('len(r)<0', '0>len(r)')
    body, other = ('[]', 'r') if false_side else ('r', '[]')
    code=f'''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return {body} if {condition} else {other}
'''
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_shadowed_len_is_not_assumed_pure_or_nonnegative():
    code='''import heapq
def len(value):
 value.reverse()
 return -1
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return r if len(r)>=0 else r
'''
    assert heapq_call_in_top_k(code)


@pytest.mark.parametrize('slice_expr',['r[:0]','r[0:0]','r[1:1]','r[:0:1]','r[len(r):]'])
def test_empty_slice_does_not_transfer_heap_result(slice_expr):
    code=f'''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return sorted(xs,reverse=True)[:max(k,0)]+{slice_expr}
'''
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_nonempty_slice_still_transfers_heap_result():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return r[:]
'''
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


@pytest.mark.parametrize('expr',['r*0','0*r'])
def test_zero_list_multiplication_does_not_transfer_result(expr):
    code=f'''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return sorted(xs,reverse=True)[:max(k,0)]+{expr}
'''
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_list_multiplication_by_one_keeps_result():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return r*1
'''
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_nonzero_slice_step_is_not_simplified():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return r[:0:step]
'''
    assert heapq_call_in_top_k(code)


def test_list_comparison_is_not_assumed_pure():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return r if r==[object()] else r
'''
    assert heapq_call_in_top_k(code)
