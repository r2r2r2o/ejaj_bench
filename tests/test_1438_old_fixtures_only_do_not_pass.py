"""test_1438_old_fixtures_only_do_not_pass — wyodrębnione z tests/test_shard08_code_rpc_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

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

