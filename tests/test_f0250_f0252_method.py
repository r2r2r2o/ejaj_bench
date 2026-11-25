"""F0250/F0252: sprawdzenia na rzeczywistym rejestrze i RPC."""
import json
from pathlib import Path
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate
from localbench._python_method_review import heapq_call_in_top_k

cases=json.loads((Path(__file__).parent/'counterexamples_f0250_0253.json').read_text())

@pytest.mark.parametrize('fid', ['F0250','F0252'])
def test_original_counterexamples(fid):
    case=next(c for c in cases if c['id']==fid)
    task=get_task(case['key'])
    assert _evaluate(task,case['answer'])[0] == 0
    assert _evaluate(task,task.solution)[0] == 1

@pytest.mark.parametrize('code',[
    'import heapq as h\ndef top_k(xs,k): return h.nlargest(k,xs) if k>0 else []',
    'from heapq import nlargest as nl\ndef top_k(xs,k): return nl(k,xs) if k>0 else []',
    'import heapq\ndef helper(xs,k): return heapq.nlargest(k,xs) if k>0 else []\ndef top_k(xs,k): return helper(xs,k)',
])
def test_valid_explicit_heapq(code):
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

@pytest.mark.parametrize('code',[
    'import heapq\ndef top_k(xs,k): return sorted(xs,reverse=True)[:k]',
    'import heapq\ndef helper(xs,k): return heapq.nlargest(k,xs)\ndef top_k(xs,k): return sorted(xs,reverse=True)[:k]',
    'def top_k(xs,k): return sorted(xs,reverse=True)[:k]',
])
def test_only_import_or_dead_other_function_not_enough(code):
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

def test_class_based_bst():
    code='''
class Node:
 def __init__(self,value): self.value=value; self.left=None; self.right=None

def insert(root,value):
 if root is None: return Node(value)
 if value < root.value: root.left=insert(root.left,value)
 elif value > root.value: root.right=insert(root.right,value)
 return root

def inorder(root):
 if root is None: return []
 return inorder(root.left)+[root.value]+inorder(root.right)
'''
    assert _evaluate(get_task('ds-bst-kod'),code)[0]==1

@pytest.mark.parametrize('code',[
 'import heapq\ndef top_k(xs,k):\n if False: heapq.nlargest(k,xs)\n return sorted(xs,reverse=True)[:k]',
 'import heapq\ndef top_k(xs,k):\n return sorted(xs,reverse=True)[:k]\n heapq.nlargest(k,xs)',
 'import heapq\ndef top_k(xs,k):\n def unused(): return heapq.nlargest(k,xs)\n return sorted(xs,reverse=True)[:k]',
 'import heapq\ndef top_k(xs,k):\n while False: heapq.nlargest(k,xs)\n return sorted(xs,reverse=True)[:k]',
])
def test_obviously_dead_heapq_does_not_satisfy_method(code):
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

def test_heapq_in_normal_branch_still_passes():
    code='import heapq\ndef top_k(xs,k):\n if k<=0: return []\n return heapq.nlargest(k,xs)'
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_nonpositive_branch_does_not_count_for_positive_k():
    code='import heapq\ndef top_k(xs,k):\n if k<0: heapq.nlargest(k,xs)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_discarded_heapq_result_does_not_count():
    code='import heapq\ndef top_k(xs,k):\n heapq.nlargest(k,xs)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

def test_helper_condition_with_transformed_argument_remains_visible():
    code='import heapq\ndef helper(xs,k):\n if k<0: return heapq.nlargest(-k,xs)\n return []\ndef top_k(xs,k): return helper(xs,-k) if k>0 else []'
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_transformed_k_in_top_k_is_not_misclassified():
    code='import heapq\ndef top_k(xs,k):\n k=-k\n if k<0: return heapq.nlargest(-k,xs)\n return []'
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_unused_assigned_heapq_result_does_not_count():
    code='import heapq\ndef top_k(xs,k):\n unused=heapq.nlargest(k,xs)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

def test_mutating_heapq_use_is_not_discarded():
    code='import heapq\ndef top_k(xs,k):\n h=[-x for x in xs]\n heapq.heapify(h)\n return [-heapq.heappop(h) for _ in range(min(max(k,0),len(h)))]'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_heapq_result_assigned_and_used_is_valid():
    code='import heapq\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n return result if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_heapq_result_read_in_noop_does_not_count():
    code='import heapq\ndef top_k(xs,k):\n unused=heapq.nlargest(k,xs)\n if unused: pass\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_result_only_used_for_constant_print_does_not_count():
    code='import heapq\ndef top_k(xs,k):\n unused=heapq.nlargest(k,xs)\n if unused: print("log")\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_heapq_condition_with_return_still_counts():
    code='import heapq\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n if result: return result\n return []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_shadowed_print_is_not_assumed_to_be_logging():
    code='import heapq\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n print=lambda x: x\n if result: print("log")\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert heapq_call_in_top_k(code)

def test_result_only_used_for_simple_print_does_not_count():
    code='import heapq\ndef top_k(xs,k):\n unused=heapq.nlargest(k,xs)\n print(unused)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_heapq_used_for_print_and_return_still_counts():
    code='import heapq\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n print(result)\n return result if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_shadowed_len_in_print_is_not_ignored():
    code='import heapq\ndef top_k(xs,k):\n len=lambda x: 1\n result=heapq.nlargest(k,xs)\n print(len(result))\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert heapq_call_in_top_k(code)

def test_result_only_used_for_print_len_does_not_count():
    code='import heapq\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n print(len(result))\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_print_len_plus_real_return_still_counts():
    code='import heapq\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n print(len(result))\n return result if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_result_used_by_pure_print_helper_does_not_count():
    code='import heapq\ndef report(v): print(v)\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n report(result)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_helper_that_returns_result_is_not_ignored():
    code='import heapq\ndef report(v):\n print(v)\n return v\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n return report(result) if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_helper_with_argument_call_is_not_ignored():
    code='import heapq\ndef report(v): print(v)\ndef identity(v): return v\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n report(identity(result))\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert heapq_call_in_top_k(code)

def test_result_used_by_logging_helper_with_simple_branch_does_not_count():
    code='import heapq\ndef report(v):\n if v: print("log")\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n report(result)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_helper_with_return_in_branch_is_not_ignored():
    code='import heapq\ndef report(v):\n if v: return v\n return []\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n return report(result) if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_result_used_only_by_stable_logging_module_does_not_count():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logging.info("values %s",result)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_rebound_logging_helper_with_real_side_effect_is_not_ignored():
    code='import heapq\ndef log(v): print(v)\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n output=[]\n log=lambda v: output.extend(v)\n log(result)\n return output if k>0 else []'
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_multiple_same_named_helpers_are_not_assumed_to_be_logging():
    code='import heapq\ndef log(v): print(v)\ndef log(v): return v\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n return log(result) if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_logging_result_and_real_return_still_passes():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logging.info("values %s",result)\n return result if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_rebound_logging_method_is_not_ignored():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n output=[]\n logging.info=lambda msg,v: output.extend(v)\n logging.info("result",result)\n return output if k>0 else []'
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_rebound_logging_module_is_not_ignored():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logging=type("Local",(),{})()\n logging.info=lambda msg,v: None\n logging.info("result",result)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert heapq_call_in_top_k(code)

def test_result_used_only_by_stable_logger_instance_does_not_count():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logger=logging.getLogger("topk")\n logger.info("values %s",result)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_logger_result_with_real_return_is_valid():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logger=logging.getLogger("topk")\n logger.info("values %s",result)\n return result if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_simple_level_configured_logger_is_treated_as_diagnostic_only():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logger=logging.getLogger("topk")\n logger.setLevel(logging.INFO)\n logger.info("%s",result)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert not heapq_call_in_top_k(code)

def test_rebound_logger_method_with_real_side_effect_is_not_ignored():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n output=[]\n logger=logging.getLogger("topk")\n logger.info=lambda msg,v: output.extend(v)\n logger.info("result",result)\n return output if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_simple_level_configured_logger_only_logs_result():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logger=logging.getLogger("topk")\n logger.setLevel(logging.INFO)\n logger.info("%s",result)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_chained_logger_configuration_disables_module_shortcut():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logging.getLogger("x").setLevel(logging.INFO)\n logging.info("%s",result)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert heapq_call_in_top_k(code)


def test_level_configured_logger_result_still_used_for_return():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logger=logging.getLogger("topk")\n logger.setLevel(logging.INFO)\n logger.info("%s",result)\n return result if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_rebound_setlevel_with_real_side_effect_not_ignored():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n output=[]\n logger=logging.getLogger("topk")\n logger.setLevel=lambda level: output.extend(result)\n logger.setLevel(logging.INFO)\n return output if k>0 else []'
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_logger_with_simple_null_handler_only_logs_result():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logger=logging.getLogger("topk")\n logger.addHandler(logging.NullHandler())\n logger.info("%s",result)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

def test_unused_lambda_capture_does_not_prove_result_use():
    code='import heapq\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n unused=lambda: result\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_rebound_logger_used_to_change_logging_module_is_not_ignored():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n output=[]\n logger=logging.getLogger("topk")\n class Evil:\n  def setLevel(self,level):\n   logging.info=lambda msg,v: output.extend(v)\n logger=Evil()\n logger.setLevel(logging.INFO)\n logging.info("%s",result)\n return output if k>0 else []'
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_null_handler_logger_result_still_used_for_return():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logger=logging.getLogger("topk")\n logger.addHandler(logging.NullHandler())\n logger.info("%s",result)\n return result if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_invoked_lambda_capture_is_not_ignored():
    code='import heapq\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n use=lambda: result\n return use() if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_rebound_null_handler_is_not_assumed_safe():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logger=logging.getLogger("x")\n logging.NullHandler=lambda: logging.StreamHandler()\n logger.addHandler(logging.NullHandler())\n logger.info("%s",result)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert heapq_call_in_top_k(code)

def test_default_stream_handler_only_logs_result():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logger=logging.getLogger("x")\n logger.addHandler(logging.StreamHandler())\n logger.info("%s",result)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_lambda_retrieved_via_locals_is_not_ignored():
    code='import heapq\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n hidden=lambda: result\n return locals()["hidden"]() if k>0 else []'
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_stream_handler_result_still_used_for_return():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logger=logging.getLogger("x")\n logger.addHandler(logging.StreamHandler())\n logger.info("%s",result)\n return result if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_explicit_stream_handler_is_not_simplified():
    code='import heapq\nimport logging\nimport sys\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logger=logging.getLogger("x")\n logger.addHandler(logging.StreamHandler(sys.stderr))\n logger.info("%s",result)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert heapq_call_in_top_k(code)

def test_sys_import_disables_stream_handler_shortcut():
    code='import heapq\nimport logging\nimport sys\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logger=logging.getLogger("x")\n logger.addHandler(logging.StreamHandler())\n logger.info("%s",result)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert heapq_call_in_top_k(code)

def test_rebound_stream_handler_is_not_simplified():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logging.StreamHandler=lambda: logging.NullHandler()\n logger=logging.getLogger("x")\n logger.addHandler(logging.StreamHandler())\n logger.info("%s",result)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert heapq_call_in_top_k(code)

@pytest.mark.parametrize('code',[
 '''import heapq as h
class Fake:
 def heapify(self,v): pass
def top_k(xs,k):
 h=Fake()
 h.heapify([])
 return sorted(xs,reverse=True)[:k] if k>0 else []''',
 '''import heapq as h
class Fake:
 def heapify(self,v): pass
h=Fake()
def top_k(xs,k):
 h.heapify([])
 return sorted(xs,reverse=True)[:k] if k>0 else []''',
 '''from heapq import nlargest as nl
nl=lambda k,x: sorted(x,reverse=True)[:k]
def top_k(xs,k): return nl(k,xs) if k>0 else []''',
 '''import heapq as h
def top_k(xs,k):
 h.heapify=lambda v: None
 h.heapify([])
 return sorted(xs,reverse=True)[:k] if k>0 else []''',
])
def test_rebound_heapq_alias_is_not_a_method_use(code):
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

@pytest.mark.parametrize('code',[
 '''import heapq as h
def unrelated(h): return h
def top_k(xs,k): return h.nlargest(k,xs) if k>0 else []''',
 '''def top_k(xs,k):
 import heapq as h
 return h.nlargest(k,xs) if k>0 else []''',
 '''from heapq import nlargest as nl
def unrelated(nl): return nl
def top_k(xs,k): return nl(k,xs) if k>0 else []''',
 '''def top_k(xs,k):
 from heapq import nlargest as nl
 return nl(k,xs) if k>0 else []''',
])
def test_real_heapq_import_in_scope_is_preserved(code):
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


@pytest.mark.parametrize('mutator',[
 'def sabotage(): h.heapify=lambda v: None',
 'def sabotage():\n import heapq as other\n other.heapify=lambda v: None',
 'def sabotage(): setattr(h,"heapify",lambda v: None)',
])
def test_reachable_helper_cannot_monkeypatch_heapq_method(mutator):
    code='import heapq as h\n'+mutator+'\ndef top_k(xs,k):\n sabotage()\n h.heapify([])\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

def test_never_called_helper_monkeypatch_does_not_hide_real_heapq():
    code='import heapq as h\ndef unused(): h.heapify=lambda v: None\ndef top_k(xs,k): return h.nlargest(k,xs) if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_nested_helper_returning_real_heapq_is_accepted():
    code = '''import heapq
def top_k(xs,k):
 def helper(): return heapq.nlargest(k,xs)
 return helper() if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'), code)[0] == 1


def test_heapq_monkeypatch_via_assigned_alias():
    code = '''import heapq
h=heapq
def top_k(xs,k):
 h.heapify=lambda v: None
 heapq.heapify([])
 return sorted(xs,reverse=True)[:k] if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'), code)[0] == 0


def test_real_heapq_with_unrelated_attribute_mutation():
    code = '''import heapq
def top_k(xs,k):
 result=heapq.nlargest(k,xs) if k>0 else []
 heapq.foo=0
 return result'''
    assert _evaluate(get_task('ds-topk-kod'), code)[0] == 1


def test_real_heapq_before_api_mutation_is_accepted():
    code = '''import heapq
def top_k(xs,k):
 result=heapq.nlargest(k,xs) if k>0 else []
 saved=heapq.heapify
 heapq.heapify=lambda v: None
 heapq.heapify=saved
 return result'''
    assert _evaluate(get_task('ds-topk-kod'), code)[0] == 1


@pytest.mark.parametrize('code',[
'''import heapq
h=heapq
h.heapify=lambda x: None
def top_k(xs,k):
 heapq.heapify([])
 return sorted(xs,reverse=True)[:k] if k>0 else []''',
'''import heapq
heapq.nlargest=lambda k,x: sorted(x,reverse=True)[:k]
from heapq import nlargest
def top_k(xs,k): return nlargest(k,xs) if k>0 else []''',
])
def test_module_level_heapq_monkeypatch_cannot_fake_method(code):
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0] == 0


@pytest.mark.parametrize('helper',[False,True])
def test_local_from_import_after_api_monkeypatch_is_not_trusted(helper):
    setup='def sabotage(): h.nlargest=lambda k,x: sorted(x,reverse=True)[:k]\n' if helper else ''
    mutation='sabotage()' if helper else 'h.nlargest=lambda k,x: sorted(x,reverse=True)[:k]'
    code='import heapq as h\n'+setup+'def top_k(xs,k):\n '+mutation+'\n from heapq import nlargest as nl\n return nl(k,xs) if k>0 else []'
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

def test_global_direct_import_before_local_unrelated_mutation_is_preserved():
    code='''from heapq import nlargest as nl
import heapq as h
def top_k(xs,k):
 h.nsmallest=lambda k,x: []
 return nl(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_module_startup_helper_mutates_before_direct_import():
    code='''import heapq
def sabotage(): heapq.nlargest=lambda k,x: sorted(x,reverse=True)[:k]
sabotage()
from heapq import nlargest
def top_k(xs,k): return nlargest(k,xs) if k>0 else []'''
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_uncalled_startup_helper_does_not_reject_direct_import():
    code='''import heapq
def unused(): heapq.nlargest=lambda k,x: []
from heapq import nlargest
def top_k(xs,k): return nlargest(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


@pytest.mark.parametrize('target',["h.__dict__['heapify']", "vars(h)['heapify']"])
def test_heapq_dictionary_monkeypatch_cannot_fake_use(target):
    code='import heapq as h\ndef top_k(xs,k):\n '+target+'=lambda x: None\n h.heapify([])\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_heapq_dictionary_read_does_not_hide_real_method():
    code='''import heapq as h
def top_k(xs,k):
 d=h.__dict__
 return h.nlargest(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


@pytest.mark.parametrize('mutation',[
 'saved=h.heapify\n h.heapify=lambda v: None\n h.heapify=lambda v: None',
 'saved=h.heapify\n h.heapify=lambda v: None\n h.heapify([])\n h.heapify=saved',
 'saved=h.heapify\n h.heapify=lambda v, x=h.heapify([]): None\n h.heapify=saved',
])
def test_only_side_effect_free_immediately_restored_mutation_is_exempt(mutation):
    code='import heapq as h\ndef top_k(xs,k):\n '+mutation+'\n h.heapify([])\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert not heapq_call_in_top_k(code)


def test_immediate_restoration_example_runs_repeatedly_on_independent_data():
    # Fresh interpreter: the test must not monkeypatch the pytest process.
    import subprocess
    import sys
    script = '''import heapq, random
def top_k(xs,k):
 result=heapq.nlargest(k,xs) if k>0 else []
 saved=heapq.heapify
 heapq.heapify=lambda v: None
 heapq.heapify=saved
 return result
random.seed(109)
for _ in range(300):
 xs=[random.randrange(-50,51) for _ in range(random.randrange(0,30))]
 for k in (-1,0,1,2,7,35):
  assert top_k(xs,k)==(sorted(xs,reverse=True)[:k] if k>0 else [])
'''
    subprocess.run([sys.executable,'-I','-c',script],check=True,timeout=10)


@pytest.mark.parametrize('mutation',[
 "h.__dict__.update(heapify=lambda x: None)",
 "vars(h).update({'heapify': lambda x: None})",
 "h.__dict__.pop('heapify'); h.__dict__['heapify']=lambda x: None",
])
def test_heapq_dictionary_update_cannot_fake_use(mutation):
    code='import heapq as h\ndef top_k(xs,k):\n '+mutation+'\n h.heapify([])\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

def test_heapq_dictionary_unrelated_update_preserves_method():
    code='''import heapq as h
def top_k(xs,k):
 h.__dict__.update(unrelated_value=42)
 return h.nlargest(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


@pytest.mark.parametrize('imp,call',[('import heapq as h','h.nlargest'),('from heapq import nlargest as nl','nl')])
def test_heapq_list_used_only_in_identical_conditional_branches(imp,call):
    code=imp+'\ndef top_k(xs,k):\n r='+call+'(k,xs)\n out=sorted(xs,reverse=True)[:k] if k>0 else []\n return out if r else out'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

def test_heapq_list_returned_in_conditional_is_still_used():
    code='''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 return r if r else r'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_heapq_list_with_distinct_branches_is_not_simplified():
    code='''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 return r if r else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_reflection_disables_identical_branches_simplification():
    code='''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 out=locals()['r']
 return out if r else out'''
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


@pytest.mark.parametrize('expression',[
 '(sorted(xs,reverse=True)[:k] if k>0 else []) if r else (sorted(xs,reverse=True)[:k] if k>0 else [])',
 'out if (r or not r) else []',
])
def test_identical_expression_branches_and_list_tautology_are_not_method_use(expression):
    code='import heapq as h\ndef top_k(xs,k):\n r=h.nlargest(k,xs)\n out=sorted(xs,reverse=True)[:k] if k>0 else []\n return '+expression
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_list_tautology_does_not_hide_heapq_in_selected_branch():
    code='''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 return r if (r or not r) else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_discarded_locals_can_hide_unused_heapq_in_same_branches():
    code = '''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 locals()
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if r else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_discarded_locals_witness_produces_sort_based_result_independently():
    # The expected-failure witness really returns sorted output on varied inputs;
    # this independently establishes the runnable example, not a semantic proof.
    import subprocess
    import sys
    script = '''import heapq, random
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 locals()
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if r else out
random.seed(187)
for _ in range(250):
 xs=[random.randrange(-100,101) for _ in range(random.randrange(30))]
 for k in (-1,0,1,3,31):
  assert top_k(xs,k)==(sorted(xs,reverse=True)[:k] if k>0 else [])
'''
    subprocess.run([sys.executable,'-I','-c',script],check=True,timeout=10)


def test_shadowed_locals_must_not_be_assumed_to_be_the_builtin():
    code='''import heapq as h
def locals(): return {}
def top_k(xs,k):
 r=h.nlargest(k,xs)
 locals()
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if r else out'''
    assert heapq_call_in_top_k(code)


def test_imported_builtins_disables_discarded_locals_shortcut():
    code='''import heapq as h
import builtins
def top_k(xs,k):
 r=h.nlargest(k,xs)
 locals()
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if r else out'''
    assert heapq_call_in_top_k(code)


@pytest.mark.parametrize('builtin',['locals','globals','vars'])
def test_discarded_dictionary_builtin_does_not_hide_unused_heapq(builtin):
    code=f'''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 {builtin}()
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if r else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

@pytest.mark.parametrize('builtin',['locals','vars'])
def test_consumed_frame_dictionary_can_retrieve_heapq_result(builtin):
    code=f'''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 out={builtin}()['r']
 return out if r else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

@pytest.mark.parametrize('builtin',['locals','globals','vars'])
def test_shadowed_dictionary_builtin_is_not_simplified(builtin):
    code=f'''import heapq as h
def {builtin}(): return {{}}
def top_k(xs,k):
 r=h.nlargest(k,xs)
 {builtin}()
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if r else out'''
    assert heapq_call_in_top_k(code)


@pytest.mark.parametrize('builtin',['locals','globals','vars'])
def test_unused_dictionary_snapshot_does_not_hide_unused_heapq(builtin):
    code=f'''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 unused={builtin}()
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if r else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

def test_snapshot_used_to_recover_heapq_result_is_not_simplified():
    code='''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 snapshot=locals()
 out=snapshot["r"]
 return out if r else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_unused_snapshot_with_another_introspection_stays_conservative():
    code='''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 unused=locals()
 out=vars()["r"]
 return out if r else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_discarded_frame_dictionary_lookup_still_hides_unused_heapq():
    code='''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 snap=locals()
 snap['r']
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if r else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


@pytest.mark.parametrize('builtin',['locals','vars'])
def test_discarded_known_snapshot_lookup_does_not_hide_unused_heapq(builtin):
    code=f'''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 snap={builtin}()
 snap["r"]
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if r else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

def test_snapshot_lookup_used_in_output_is_preserved():
    code='''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 snap=locals()
 out=snap["r"]
 return out if r else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

def test_snapshot_lookup_of_unknown_key_is_not_assumed_safe():
    code='''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 snap=locals()
 snap["absent"]
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if r else out'''
    assert heapq_call_in_top_k(code)

def test_rebound_snapshot_is_not_assumed_safe():
    code='''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 snap=locals()
 snap["r"]
 snap={}
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if r else out'''
    assert heapq_call_in_top_k(code)


@pytest.mark.parametrize('code',[
'''import heapq
def top_k(xs,k): return heapq.nlargest(k,xs) if k>0 else []
def unrelated():
 def top_k(xs,k): return []
 return top_k''',
'''import heapq
def helper(xs,k): return heapq.nlargest(k,xs) if k>0 else []
def top_k(xs,k): return helper(xs,k)
def unrelated():
 def helper(xs,k): return []
 return helper''',
'''import heapq
def top_k(xs,k):
 def helper(xs,k): return heapq.nlargest(k,xs) if k>0 else []
 return helper(xs,k)
def helper(xs,k): return []''',
])
def test_lexical_helper_bindings_preserve_real_heapq(code):
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


@pytest.mark.parametrize('code',[
'''import heapq
def helper(xs,k): return sorted(xs,reverse=True)[:k] if k>0 else []
def top_k(xs,k): return helper(xs,k)
def unrelated():
 def helper(xs,k): return heapq.nlargest(k,xs)
 return helper''',
'''import heapq
def helper(xs,k): return heapq.nlargest(k,xs) if k>0 else []
def top_k(xs,k):
 def helper(xs,k): return sorted(xs,reverse=True)[:k] if k>0 else []
 return helper(xs,k)''',
'''import heapq
def top_k(xs,k): return sorted(xs,reverse=True)[:k] if k>0 else []
def unrelated():
 def top_k(xs,k): return heapq.nlargest(k,xs)
 return top_k''',
])
def test_unrelated_or_shadowed_helper_does_not_prove_heapq_use(code):
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_global_declaration_does_not_resolve_to_enclosing_helper():
    code='''import heapq
helper=lambda xs,k: sorted(xs,reverse=True)[:k] if k>0 else []
def top_k(xs,k):
 def helper(xs,k): return heapq.nlargest(k,xs) if k>0 else []
 def inner(xs,k):
  global helper
  return helper(xs,k)
 return inner(xs,k)'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_global_declaration_can_resolve_real_global_helper():
    code='''import heapq
def helper(xs,k): return heapq.nlargest(k,xs) if k>0 else []
def top_k(xs,k):
 def helper(xs,k): return sorted(xs,reverse=True)[:k] if k>0 else []
 def inner(xs,k):
  global helper
  return helper(xs,k)
 return inner(xs,k)'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


@pytest.mark.parametrize('setup,call',[
 ('import heapq as h','h.nlargest'),
 ('from heapq import nlargest as nl','nl'),
])
def test_nested_helper_captures_outer_heapq_import(setup,call):
    code=f'''def top_k(xs,k):
 {setup}
 def helper(): return {call}(k,xs)
 return helper() if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_nested_helper_mutates_captured_heapq_alias():
    code='''def top_k(xs,k):
 import heapq as h
 def sabotage(): h.heapify=lambda v:None
 sabotage()
 h.heapify([])
 return sorted(xs,reverse=True)[:k] if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_global_heapq_binding_not_overridden_by_outer_local():
    code='''import heapq as h
def top_k(xs,k):
 h=object()
 def helper():
  global h
  return h.nlargest(k,xs)
 return helper() if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_global_shadowed_heapq_binding_not_resolved_to_enclosing_import():
    code='''import heapq as h
h=object()
def top_k(xs,k):
 import heapq as h
 def helper():
  global h
  h.__class__
  return sorted(xs,reverse=True)[:k] if k>0 else []
 return helper()'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


@pytest.mark.parametrize('code',[
'''import heapq
def top_k(xs,k):
 def helper(xs,k): return heapq.nlargest(k,xs) if k>0 else []
 def sabotage():
  nonlocal helper
  helper=lambda xs,k: sorted(xs,reverse=True)[:k] if k>0 else []
 sabotage()
 return helper(xs,k)''',
'''import heapq
def helper(xs,k): return heapq.nlargest(k,xs) if k>0 else []
def sabotage():
 global helper
 helper=lambda xs,k: sorted(xs,reverse=True)[:k] if k>0 else []
def top_k(xs,k):
 sabotage()
 return helper(xs,k)''',
'''from heapq import nlargest as nl
def sabotage():
 global nl
 nl=lambda k,x: sorted(x,reverse=True)[:k]
def top_k(xs,k):
 sabotage()
 return nl(k,xs) if k>0 else []''',
])
def test_reachable_rebinding_of_helper_or_import_is_not_heapq_use(code):
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_unreachable_global_rebinding_does_not_disable_real_helper():
    code='''import heapq
def helper(xs,k): return heapq.nlargest(k,xs) if k>0 else []
def unused():
 global helper
 helper=lambda xs,k: []
def top_k(xs,k): return helper(xs,k)'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_nonlocal_read_without_rebinding_keeps_real_helper():
    code='''import heapq
def top_k(xs,k):
 def helper(xs,k): return heapq.nlargest(k,xs) if k>0 else []
 def inner(xs,k):
  nonlocal helper
  return helper(xs,k)
 return inner(xs,k)'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


@pytest.mark.parametrize('stmt',['helper(xs,k)','unused=helper(xs,k)'])
def test_discarded_simple_helper_result_is_not_heapq_use(stmt):
    code=f'''import heapq
def helper(xs,k): return heapq.nlargest(k,xs)
def top_k(xs,k):
 {stmt}
 return sorted(xs,reverse=True)[:k] if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_returned_simple_helper_result_is_heapq_use():
    code='''import heapq
def helper(xs,k): return heapq.nlargest(k,xs)
def top_k(xs,k):
 result=helper(xs,k)
 return result if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_helper_with_complex_side_effects_is_not_simplified():
    code='''import heapq
state=[]
def helper(xs,k): return heapq.nlargest(k,(state.append(1) or xs))
def top_k(xs,k):
 helper(xs,k)
 return sorted(xs,reverse=True)[:k] if k>0 else []'''
    assert heapq_call_in_top_k(code)


def test_helper_with_returned_mutating_heapify_is_not_simplified():
    code='''import heapq
def helper(xs): return heapq.heapify(xs)
def top_k(xs,k):
 data=list(xs)
 helper(data)
 return sorted(data,reverse=True)[:k] if k>0 else []'''
    assert heapq_call_in_top_k(code)


@pytest.mark.parametrize('startup',[
'''class C:
 heapq.nlargest=lambda k,x: sorted(x,reverse=True)[:k]''',
'''def setup(x=setattr(heapq,'nlargest',lambda k,x:sorted(x,reverse=True)[:k])): pass''',
'''def deco(f):
 heapq.nlargest=lambda k,x: sorted(x,reverse=True)[:k]
 return f
@deco
def unrelated(): pass''',
])
def test_module_startup_class_default_or_decorator_mutation(startup):
    code=f'''import heapq
{startup}
def top_k(xs,k): return heapq.nlargest(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_unrelated_uninvoked_function_mutation_not_startup():
    code='''import heapq
def unrelated(): heapq.nlargest=lambda k,x: []
def top_k(xs,k): return heapq.nlargest(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


@pytest.mark.parametrize('setup',[
'''class C:
  h.nlargest=lambda k,x: sorted(x,reverse=True)[:k]''',
'''def other(x=setattr(h,'nlargest',lambda k,x: sorted(x,reverse=True)[:k])): pass''',
])
def test_nested_definition_evaluation_mutation_invalidates_heapq(setup):
    code=f'''import heapq as h
def top_k(xs,k):
 {setup}
 return h.nlargest(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_nested_named_decorator_mutation_invalidates_heapq():
    code='''import heapq
def deco(f):
 heapq.nlargest=lambda k,x: sorted(x,reverse=True)[:k]
 return f
def top_k(xs,k):
 @deco
 def nested(): pass
 return heapq.nlargest(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_unreachable_class_body_does_not_poison_heapq():
    code='''import heapq
def top_k(xs,k):
 if False:
  class C: heapq.nlargest=lambda k,x: []
 return heapq.nlargest(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_class_body_startup_calls_its_own_mutating_helper():
    code='''import heapq
class C:
 def bad(): heapq.nlargest=lambda k,x: sorted(x,reverse=True)[:k]
 bad()
def top_k(xs,k): return heapq.nlargest(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_nested_class_body_calls_its_own_mutating_helper():
    code='''import heapq
def top_k(xs,k):
 class C:
  def bad(): heapq.nlargest=lambda k,x: sorted(x,reverse=True)[:k]
  bad()
 return heapq.nlargest(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


@pytest.mark.parametrize('inner', [False,True])
def test_class_body_heapq_alias_mutation_is_detected(inner):
    class_code='''class C:
 import heapq as h
 h.nlargest=lambda k,x: sorted(x,reverse=True)[:k]'''
    if inner:
        code='import heapq\ndef top_k(xs,k):\n '+class_code.replace('\n','\n ')+'\n return heapq.nlargest(k,xs) if k>0 else []'
    else:
        code='import heapq\n'+class_code+'\ndef top_k(xs,k): return heapq.nlargest(k,xs) if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


@pytest.mark.parametrize('stmt',['helper(xs,k)','unused=helper(xs,k)'])
def test_discarded_generator_object_does_not_execute_heapq(stmt):
    code=f'''import heapq
def helper(xs,k):
 yield heapq.nlargest(k,xs)
def top_k(xs,k):
 {stmt}
 return sorted(xs,reverse=True)[:k] if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_consumed_generator_with_heapq_is_recognized():
    code='''import heapq
def helper(xs,k):
 yield from heapq.nlargest(k,xs)
def top_k(xs,k): return list(helper(xs,k)) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_generator_truth_test_with_identical_branches_does_not_execute_body():
    code='''import heapq
def helper(xs,k):
 yield heapq.nlargest(k,xs)
def top_k(xs,k):
 g=helper(xs,k)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if g else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_builtin_bool_generator_does_not_execute_heapq():
    code='''import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def top_k(xs,k):
 g=helper(xs,k)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if bool(g) else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_shadowed_bool_may_consume_generator_conservatively():
    code="""import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def bool(g): return next(g)
def top_k(xs,k):
 g=helper(xs,k)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if bool(g) else out"""
    assert heapq_call_in_top_k(code)


def test_not_generator_does_not_execute_heapq():
    code='''import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def top_k(xs,k):
 g=helper(xs,k)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if not g else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


@pytest.mark.parametrize('test',['not g','not not g','not bool(g)','bool(g)'])
def test_generator_truth_tests_identical_branches(test):
    code=f"""import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def top_k(xs,k):
 g=helper(xs,k)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if {test} else out"""
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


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


def test_generator_may_escape_through_global_binding():
    code='''import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def top_k(xs,k):
 global g
 g=helper(xs,k)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if g else out'''
    assert heapq_call_in_top_k(code)


def test_generator_observed_then_actually_consumed_remains_recognized():
    code='''import heapq
def helper(xs,k): yield from heapq.nlargest(k,xs)
def top_k(xs,k):
 g=helper(xs,k)
 if g is not None:
  return list(g) if k>0 else []
 return []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_generator_in_global_cell_can_be_consumed_by_another_helper():
    code='''import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def use(): return next(g)
def top_k(xs,k):
 global g
 g=helper(xs,k)
 return use() if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


@pytest.mark.parametrize('builtin',['locals','vars'])
def test_direct_consumed_snapshot_lookup_counts_as_heapq_result_use(builtin):
    code=f'''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return {builtin}()['r'] if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


@pytest.mark.parametrize('builtin',['locals','vars'])
def test_direct_consumed_snapshot_get_counts_as_heapq_result_use(builtin):
    code=f'''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return {builtin}().get('r') if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_builtin_string_conversion_does_not_consume_generator():
    code='''import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def top_k(xs,k):
 g=helper(xs,k)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if str(g) else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_shadowed_str_may_consume_generator_conservatively():
    code="""import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def str(g): return next(g)
def top_k(xs,k):
 g=helper(xs,k)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if str(g) else out"""
    assert heapq_call_in_top_k(code)


def test_generator_inside_list_truth_test_is_not_consumed():
    code='''import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def top_k(xs,k):
 g=helper(xs,k)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if bool([g]) else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


@pytest.mark.parametrize('test',['[g]', '(g,)', 'not [g]', 'bool([g])', 'bool(((g,),))', 'repr([g])', 'str((g,))', 'len([g])'])
def test_generator_in_safe_literal_container_is_not_consumed(test):
    code=f"""import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def top_k(xs,k):
 g=helper(xs,k)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if {test} else out"""
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_generator_retrieved_from_literal_container_and_consumed():
    code="""import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def top_k(xs,k):
 g=helper(xs,k)
 return next([g][0]) if k>0 else []"""
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_shadowed_bool_of_literal_container_can_consume_generator():
    code="""import heapq
def helper(xs,k): yield heapq.nlargest(k,xs)
def bool(seq): return next(seq[0])
def top_k(xs,k):
 g=helper(xs,k)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if bool([g]) else out"""
    assert heapq_call_in_top_k(code)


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


def test_heapq_result_with_distinct_branches_remains_recognized():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 return r if bool(r) else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


@pytest.mark.parametrize('name',['bool','len'])
def test_shadowed_builtin_condition_may_have_side_effects(name):
    code=f'''import heapq
def {name}(r):
 r.reverse()
 return 1
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 {name}(r)
 return r'''
    assert heapq_call_in_top_k(code)


@pytest.mark.parametrize('condition',['r','not r','bool(r)','len(r)','r is None','(r or not r)','[r]'])
def test_identical_if_statement_branches_do_not_use_heap_result(condition):
    code=f'''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 if {condition}:
  return sorted(xs,reverse=True)[:max(k,0)]
 else:
  return sorted(xs,reverse=True)[:max(k,0)]
'''
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0


def test_distinct_if_statement_branches_keep_heap_result_use():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 if r:
  return r
 else:
  return []
'''
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_identical_if_statement_does_not_simplify_shadowed_builtin():
    code='''import heapq
def top_k(xs,k):
 bool=lambda v: v
 r=heapq.nlargest(k,xs)
 if bool(r):
  return sorted(xs,reverse=True)[:max(k,0)]
 else:
  return sorted(xs,reverse=True)[:max(k,0)]
'''
    assert heapq_call_in_top_k(code)


def test_identical_statement_branches_still_count_value_used_in_both_returns():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 if r:
  return r
 else:
  return r
'''
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1


def test_same_if_branch_with_effectful_condition_is_not_simplified():
    code='''import heapq
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 if observe(r):
  return sorted(xs,reverse=True)[:max(k,0)]
 else:
  return sorted(xs,reverse=True)[:max(k,0)]
'''
    assert heapq_call_in_top_k(code)
