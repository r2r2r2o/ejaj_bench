import importlib.util,sys
from pathlib import Path
import pytest
from localbench.quality import _evaluate
root=Path(__file__).resolve().parents[1]/'localbench/tasks'
def load(n):
 s=importlib.util.spec_from_file_location('localbench.tasks._probe_'+n,root/(n+'.py'))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
@pytest.fixture
def task():
 prior=sys.modules.get('localbench.tasks._cleft_review');sys.modules['localbench.tasks._cleft_review']=load('_cleft_review')
 old_grpc=sys.modules.get('localbench.tasks._grpc_review')
 spec=importlib.util.spec_from_file_location('localbench.tasks._grpc_review',root/'_grpc_review.py')
 grpc=importlib.util.module_from_spec(spec);spec.loader.exec_module(grpc);sys.modules['localbench.tasks._grpc_review']=grpc
 try:
  m=load('etap35_u');items=[];m.register=items.extend;m.fill();yield next(x for x in items if x.key=='en-u-cleft-sentences')
 finally:
  if prior is None:sys.modules.pop('localbench.tasks._cleft_review',None)
  else:sys.modules['localbench.tasks._cleft_review']=prior
  if old_grpc is None:sys.modules.pop('localbench.tasks._grpc_review',None)
  else:sys.modules['localbench.tasks._grpc_review']=old_grpc

def test_focused_sentences_and_explanation(task):
 good='It was the manager that approved the budget. It was the budget that the manager approved. These cleft sentences preserve the original proposition, but foreground the person in the first and the object in the second.'
 different='It was the manager that rejected the budget. It was the budget that the manager approved. These preserve the original proposition and focus on person and object.'
 partial='It was the manager who approved the budget. It was the manager who approved the budget. Same meaning, different focus.'
 for x in (good,task.solution): assert _evaluate(task,x)[0]==1,(x,_evaluate(task,x))
 reverse='It was the budget that the manager approved. It was the manager who approved the budget. Same meaning, different focus.'
 for x in (different,partial,reverse,task.prompt): assert _evaluate(task,x)[0]<2/3,(x,_evaluate(task,x))

def test_later_denial(task):
 a='It was the manager that approved the budget. It was the budget that the manager approved. These preserve the original proposition and focus on person and object. In fact, the manager rejected it.'
 assert _evaluate(task,a)[0]<2/3

def test_earlier_wrong_then_correct(task):
 a='The manager rejected the budget. Correction: it was the manager who approved the budget. It was the budget that the manager approved. Same meaning, different focus.'
 assert _evaluate(task,a)[0]==1, _evaluate(task,a)

def test_new_contradiction_variant(task):
 a='It was the manager that approved the budget. It was the budget that the manager approved. Same meaning, different focus. The truth is that the budget was not approved by the manager.'
 assert _evaluate(task,a)[0]<2/3
