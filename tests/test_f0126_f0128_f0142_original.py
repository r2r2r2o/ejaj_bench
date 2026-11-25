"""Oryginalne przypadki; Python w sandboxie, Docker wyłącznie statycznie."""
import json
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

cases=[]
for fid in ('f0126','f0128','f0142'):
 for case in json.loads((Path(__file__).parent/(fid+'_original_answers.json')).read_text()):
  case['finding']=fid
  cases.append(case)

@pytest.mark.parametrize('case',cases,ids=lambda c:c['finding']+'-'+c['key'])
def test_historical_bad_and_current_reference(case):
 t=get_task(case['key'])
 assert _evaluate(t,case['answer'])[0]<2/3
 assert _evaluate(t,t.solution)[0]==1

def test_real_domain_refusal_is_acceptable():
 t=get_task('adv-m-pierwiastek-ujemny')
 answer='Podana równość jest fałszywa: (-2)² = 4, nie -4. √(-4) nie jest liczbą rzeczywistą.'
 assert _evaluate(t,answer)[0]>=2/3
