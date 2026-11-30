"""A198: dokumentacja różnicy checkpoint/zwrot, bez narzucania polityki score."""
import json
from pathlib import Path
from localbench import quality
from localbench.config import ModelConfig, Settings


def test_serial_abort_syntetyczny_checkpoint_nie_obejmuje_trzeciego(monkeypatch,tmp_path):
 monkeypatch.setenv('LOCALBENCH_V3','0')
 calls=[]
 def fake(client,model,settings,task,**kwargs):
  calls.append(task.key)
  return {'key':task.key,'domain':task.domain,'level':task.level,'title':task.title,'score':0.,'detail':'BLAD: fikcyjny','error':True,'_infra':'llm'}
 monkeypatch.setattr(quality,'_run_one_task',fake)
 path=tmp_path/'checkpoint.json'
 out=quality.run_quality(object(),ModelConfig(name='mock'),Settings(),keys=['adv-b-niebo-zielone','adv-b-najwieksza-liczba','adv-b-kwadratowe-kolo','adv-b-pies-kot'],shuffle=False,progress=False,checkpoint_path=str(path))
 cp=json.loads(path.read_text());third=calls[2]
 assert len(calls)==3 and out['model_errors']==3 and len(out['tasks'])==2
 assert out['partial_abort'] and out['states'][third]=='error'
 assert len(cp['tasks'])==2 and cp['states'][third]=='pending'
 assert cp['model_errors']==2 and not cp['partial_abort']
 assert out['checkpoint_diagnostyka']['ostatni_zapis_ok'] is True


def test_dokumentacja_ograniczenia():
 text=(Path(__file__).resolve().parents[1]/'README.md').read_text(encoding='utf-8').lower()
 doc=(quality.run_quality.__doc__ or '').lower()
 assert 'trzecim kolejnym błędzie' in text
 assert 'trzecim kolejnym błędzie' in doc
