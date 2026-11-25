"""F0287: changing the question to specify the complement, not banning good with."""
import importlib.util,sys
from pathlib import Path
from localbench.quality import _evaluate
root=Path(__file__).resolve().parents[1]/'localbench/tasks'
def load(name):
 spec=importlib.util.spec_from_file_location('localbench.tasks._stage_'+name,root/(name+'.py'))
 obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj);return obj

def test_unambiguous_specific_collocation():
 prior=sys.modules.get('localbench.tasks._english_review')
 sys.modules['localbench.tasks._english_review']=load('_english_review')
 try:
  mod=load('lang_en');t=next(t for t in mod._T if t.key=='en-collocations')
  load('_uzupelnienia').attach([t])
  assert 'good ___ maths' in t.prompt
  assert _evaluate(t,'1) on, 2) of, 3) at, 4) in')[0]==1
  assert _evaluate(t,'1) on, 2) of, 3) with, 4) in')[0]==0
  assert _evaluate(t,t.solution)[0]==1
  assert _evaluate(t,t.prompt)[0]<.5
 finally:
  if prior is None:sys.modules.pop('localbench.tasks._english_review',None)
  else:sys.modules['localbench.tasks._english_review']=prior
