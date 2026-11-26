"""test_1439_independent_correct_alternative — wyodrębnione z tests/test_shard08_code_rpc_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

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

