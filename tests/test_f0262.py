import importlib.util
from pathlib import Path
from localbench.tasks import get_task
from localbench.quality import _evaluate

p=Path(__file__).resolve().parents[1]/'localbench/tasks/_english_review.py'
s=importlib.util.spec_from_file_location('localbench.tasks._f0262_probe',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)

def test_exact_cases_and_dispatch():
 t=get_task('en-grammar-tense');old=t.evaluator
 good=['She went to the store yesterday.\nRule: Use the past simple for a completed action at a specified past time such as yesterday.',
       'She went to the store yesterday.\nRule: The simple past is used with a definite time in the past.']
 bad=['She has gone to the store yesterday.\nRule: Use the present perfect with yesterday.',
      'She went to the store yesterday.\nRule: Do not use the past simple with yesterday.',
      'She went to the store yesterday.', 'Rule: past simple yesterday']
 try:
  t.evaluator=m.tense
  for x in good: assert _evaluate(t,x)[0]==1,(x,_evaluate(t,x))
  for x in bad: assert _evaluate(t,x)[0]==0,(x,_evaluate(t,x))
  assert _evaluate(t,t.prompt)[0]==0
 finally:t.evaluator=old

def test_staged_registration_and_late_overrides():
 import sys
 root=p.parent
 def load(name):
  spec=importlib.util.spec_from_file_location('localbench.tasks._stage_'+name,root/(name+'.py'))
  obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj);return obj
 prior=sys.modules.get('localbench.tasks._english_review')
 sys.modules['localbench.tasks._english_review']=m
 try:
  lang=load('lang_en');task=next(t for t in lang._T if t.key=='en-grammar-tense')
  groups=load('_grupy_ocena');supplement=load('_uzupelnienia')
  supplement.attach([task]);groups.attach([task])
  assert task.evaluator is m.tense
  assert _evaluate(task,task.solution)[0]==1
  assert 'has gone' not in task.solution.lower()
  assert _evaluate(task,'She has gone to the store yesterday.\nRule: Use the present perfect with yesterday.')[0]==0
 finally:
  if prior is None:sys.modules.pop('localbench.tasks._english_review',None)
  else:sys.modules['localbench.tasks._english_review']=prior
