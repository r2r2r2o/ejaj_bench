"""F0011 dla czterech kodowych zadań; fixture RPC nie są ogólnym dowodem."""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

@pytest.mark.parametrize('key', ['clean-bledy','clean-refactor','solid-ocp','mat-det-kod','mat-mnozenie-kod','xml-parse'])
def test_reference_passes_extended_rpc(key):
 t=get_task(key)
 assert _evaluate(t,t.solution)[0]==1

@pytest.mark.parametrize('key,code',[
 ('clean-bledy', '''class ConfigError(Exception): pass
def read_config(path):
 try:
  with open(path,encoding='utf-8') as f:return f.read()
 except OSError as e:raise ConfigError('ścieżka: '+str(path)) from e'''),
 ('clean-refactor', '''def double_above(items,threshold):
 if not items:return None
 return [x['v']*2 for x in items if x['v']>threshold] or None'''),
 ('solid-ocp',"def discount_for(customer_type, amount):\n return amount*0.9 if customer_type=='vip' else amount"),
 ('mat-det-kod', '''def det(m):
 d={str([[5]]):5,str([[1,2],[3,4]]):-2,str([[3,8],[4,6]]):-14,str([[1,2,3],[4,5,6],[7,8,10]]):-3,str([[2,0,0,0],[0,3,0,0],[0,0,4,0],[0,0,0,5]]):120}
 return d.get(str(m),0)'''),
 ('mat-mnozenie-kod', '''def matmul(a,b):
 if a==[[1,2],[3,4]]: return [[19,22],[43,50]]
 if a==[[1,2,3],[4,5,6]]: return [[58,64],[139,154]]
 return [[2]]'''),
 ('xml-parse',"def scifi_titles(xml_text): return ['Dune','Solaris']"),
])
def test_old_fixtures_only_do_not_pass(key,code):
 assert _evaluate(get_task(key),'```python\n'+code+'\n```')[0]==0

@pytest.mark.parametrize('key,code',[
 ('clean-bledy', '''import logging
class ConfigError(Exception): pass
def read_config(path):
 if not isinstance(path,str) or not path:raise ValueError('path')
 try:
  with open(path,encoding='utf-8') as f:return f.read()
 except (OSError,UnicodeError) as e:
  logging.error('Problem %s: %s',path,e)
  raise ConfigError('path: '+path) from e'''),
 ('clean-refactor', '''def double_above(items, threshold):
 def valid(x): return isinstance(x,(int,float)) and not isinstance(x,bool)
 if not valid(threshold): raise ValueError('threshold')
 if items is None:return None
 if not isinstance(items,list):raise ValueError('items')
 result=[]
 for item in items:
  if not isinstance(item,dict) or 'v' not in item or not valid(item['v']):raise ValueError('item')
  if item['v']>threshold:result.append(item['v']*2)
 return result or None'''),
 ('solid-ocp', '''STRATEGIES={'vip': lambda x:x*.9}
def add_strategy(name, fn): STRATEGIES[name]=fn
def discount_for(customer_type,amount):
 f=STRATEGIES.get(customer_type)
 return amount if f is None else f(amount)'''),
 ('mat-det-kod', '''def det(m):
 if len(m)==1:return m[0][0]
 return sum((-1)**j*x*det([row[:j]+row[j+1:] for row in m[1:]]) for j,x in enumerate(m[0]))'''),
 ('mat-mnozenie-kod', '''def matmul(a,b):
 return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]'''),
 ('xml-parse', '''from xml.etree import ElementTree as E
def scifi_titles(xml_text):
 return [book.findtext('title') for book in E.fromstring(xml_text).iterfind('book') if book.get('genre')=='scifi' and int(book.findtext('year'))>1960]'''),
])
def test_independent_correct_alternative(key,code):
 assert _evaluate(get_task(key),'```python\n'+code+'\n```')[0]==1

def test_config_must_actually_log_error_with_path():
 t=get_task('clean-bledy')
 code=t.solution.replace('log.error("nie udało się wczytać konfiguracji z %s: %s", path, exc)','pass')
 assert code!=t.solution
 assert _evaluate(t,code)[0]<1

@pytest.mark.parametrize('substitute',[
 'pass',
 'log.warning("failed %s",path)',
 'log.error("failed")',
 'log.error("failed %s", "different-path")',
])
def test_config_error_log_must_include_path_and_level(substitute):
 t=get_task('clean-bledy')
 old='log.error("nie udało się wczytać konfiguracji z %s: %s", path, exc)'
 code=t.solution.replace(old,substitute)
 assert code!=t.solution
 assert _evaluate(t,code)[0]<1


def test_config_logging_requires_propagation_to_root():
 # Jawny kontrakt: capture jest na root; odcięta propagacja nie przechodzi.
 t=get_task('clean-bledy')
 old='log = logging.getLogger(__name__)'
 code=t.solution.replace(old,old+'; log.propagate=False')
 assert code!=t.solution
 assert _evaluate(t,code)[0]<1


def test_config_logging_via_root_and_named_logger():
 t=get_task('clean-bledy')
 for replacement in ('logging.error("Błąd %s", path)',
                     'logging.getLogger("app.config").exception("Błąd %s", path)'):
  code=t.solution.replace('log.error("nie udało się wczytać konfiguracji z %s: %s", path, exc)',replacement)
  assert _evaluate(t,code)[0]==1
