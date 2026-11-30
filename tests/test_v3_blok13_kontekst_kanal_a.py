"""Dokumentacja A220/B159: spójność używa pełnej B, nie widocznego prefiksu."""
import json
from pathlib import Path
from types import SimpleNamespace
from localbench.tasks import get_task
from localbench.util import truncate
from localbench.v3.spec import TaskSpec
from localbench.v3.self_grade import run_channel_a
from localbench.v3.verifiers import ConsistencyVerifier


def test_prefiks_zadania_a_i_pelne_b_we_wskazniku_moga_dawac_rozne_wyniki():
 spec=TaskSpec.from_task(get_task('wiedza-stolice'))
 a=json.dumps({'wynik':'Warszawa','pewnosc':.9},ensure_ascii=False)
 class Client:
  def __init__(self):self.prompts=[]
  def reset_context(self):return {'slots_total':1,'slots_erased':1,'slots_erase_confirmed':True}
  def chat(self,model,messages,**kwargs):
   self.prompts.append(messages[1]['content']);return SimpleNamespace(text=a)
 c=Client();prefix='x'*4000; b1=prefix+' Warszawa';b2=prefix+' aaaaaaaa'
 r1=run_channel_a(c,SimpleNamespace(name='fake'),SimpleNamespace(seed=7),spec,b1)
 r2=run_channel_a(c,SimpleNamespace(name='fake'),SimpleNamespace(seed=7),spec,b2)
 assert c.prompts[0]==c.prompts[1] and 'Warszawa' not in c.prompts[0]
 assert r1['channel_a_input_b_truncated'] and r2['channel_a_input_b_truncated']
 assert (r1['channel_a_consistency'],r2['channel_a_consistency'])==(1.,0.)
 assert ConsistencyVerifier().consistency(spec,a,truncate(b1,4000))[0]==0


def test_readme_zastrzega_rozne_wejscia():
 text=(Path(__file__).resolve().parents[1]/'README.md').read_text()
 assert 'heurystyka `channel_a_consistency` porównuje A z pełną odpowiedzią B' in text
 assert 'nie tylko z tekstem widocznym w żądaniu A' in text
