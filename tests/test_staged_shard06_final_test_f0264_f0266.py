import importlib.util,sys
from pathlib import Path
import pytest
from localbench.quality import _evaluate
root=Path(__file__).resolve().parents[1]/'localbench/tasks'
def load(name):
 s=importlib.util.spec_from_file_location('localbench.tasks._probe_'+name,root/(name+'.py'))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

@pytest.fixture
def tasks():
 prior=sys.modules.get('localbench.tasks._english_review');sys.modules['localbench.tasks._english_review']=load('_english_review')
 try:
  module=load('lang_en');load('_uzupelnienia').attach(module._T)
  yield {t.key:t for t in module._T}
 finally:
  if prior is None:sys.modules.pop('localbench.tasks._english_review',None)
  else:sys.modules['localbench.tasks._english_review']=prior

def test_countability(tasks):
 t=tasks['en-language-detection']
 good='Fewer is used with countable nouns; less is used with uncountable nouns. Examples: fewer chairs, less water.'
 bad='Use fewer with uncountable nouns, such as fewer water, and less with countable nouns, such as less chairs.'
 assert _evaluate(t,good)[0]==1, _evaluate(t,good)
 assert _evaluate(t,bad)[0]<2/3
 assert _evaluate(t,t.solution)[0]==1, _evaluate(t,t.solution)
 assert _evaluate(t,t.prompt)[0]<.5

def test_register(tasks):
 t=tasks['en-register']
 good='Dear Team, could you please investigate the failing build? We are blocked and would appreciate a quick fix. Thank you.'
 bad='Dear Team, could you please reserve a table for our celebration? Thank you.'
 not_blocked='Dear Team, could you please fix the failing build promptly? We are not blocked. Thank you.'
 for a in [good,t.solution]: assert _evaluate(t,a)[0]==1,(a,_evaluate(t,a))
 for a in [bad,not_blocked,t.prompt]: assert _evaluate(t,a)[0]<2/3,(a,_evaluate(t,a))

def test_idiom(tasks):
 t=tasks['en-idiom']
 good='To bite the bullet means to face an unpleasant task. At work, our team bit the bullet and told the client about the delay.'
 bad='To bite the bullet means to accept and face an unpleasant or difficult task.'
 assert _evaluate(t,good)[0]==1, _evaluate(t,good)
 assert _evaluate(t,bad)[0]==.5
 assert _evaluate(t,t.solution)[0]==1, _evaluate(t,t.solution)
 assert _evaluate(t,t.prompt)[0]<.5

def test_countability_later_contradiction(tasks):
 t=tasks['en-language-detection']
 a='Fewer is used with countable nouns; less is used with uncountable nouns. Examples: fewer chairs, less water. The preceding rule and examples are all wrong.'
 assert _evaluate(t,a)[0]<2/3

def test_register_stale_status(tasks):
 t=tasks['en-register']
 a='Dear Team, the build is failing; please investigate promptly. We were blocked earlier, but the issue is now resolved. Thank you.'
 assert _evaluate(t,a)[0]<2/3

def test_wrong_rule_corrected_before_final_answer(tasks):
 t=tasks['en-language-detection']
 a='The preceding rule is wrong. Fewer is for countable nouns; less is for uncountable nouns. Examples: fewer chairs, less water.'
 assert _evaluate(t,a)[0]==1,_evaluate(t,a)

def test_email_still_unresolved(tasks):
 t=tasks['en-register']
 a='Dear Team, our build is failing and the issue is not resolved; we remain blocked. Could you please investigate promptly? Thank you.'
 assert _evaluate(t,a)[0]==1,_evaluate(t,a)

def test_new_countability_retraction(tasks):
 a='Fewer is used with countable nouns; less is used with uncountable nouns. Examples: fewer chairs, less water. Everything stated above is untrue.'
 assert _evaluate(tasks['en-language-detection'],a)[0]<2/3
