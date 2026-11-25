import importlib.util,sys
from pathlib import Path
import pytest
from localbench.quality import _evaluate
root=Path(__file__).resolve().parents[1]/'localbench/tasks'
def load(name):
 spec=importlib.util.spec_from_file_location('localbench.tasks._staged_'+name,root/(name+'.py'))
 m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

@pytest.fixture
def staged_task():
 prior=sys.modules.get('localbench.tasks._english_review')
 sys.modules['localbench.tasks._english_review']=load('_english_review')
 try:
  t=next(t for t in load('lang_en')._T if t.key=='en-phrasal')
  load('_uzupelnienia').attach([t]);yield t
 finally:
  if prior is None:sys.modules.pop('localbench.tasks._english_review',None)
  else:sys.modules['localbench.tasks._english_review']=prior

def test_paired_answers_and_grammatical_tense(staged_task):
 t=staged_task
 for answer in ['1) determine, 2) postponed, 3) abandoned', '1) identify\n2) delayed\n3) relinquished']:
  assert _evaluate(t,answer)[0]==1,(answer,_evaluate(t,answer))
 for answer in ['1) abandon, 2) determine, 3) postpone',
                '1) determine, 2) postpone, 3) abandon',
                '1) determine, 2) postponed, 3) abandonedly',
                '1) determine, 2) postponed, 3) abandoned, 3) relinquished',t.prompt]:
  assert _evaluate(t,answer)[0]==0,(answer,_evaluate(t,answer))
 assert _evaluate(t,t.solution)[0]==1

def test_all_permutations_stay_bound_to_number(staged_task):
 from itertools import permutations
 words=('determine','postponed','abandoned')
 for p in permutations(words):
  text=f'1) {p[0]}, 2) {p[1]}, 3) {p[2]}'
  assert (_evaluate(staged_task,text)[0]==1) == (p==words),text
