"""A162: dokumentuje faktyczny zakres reset_context_per_task, bez serwera."""
import json
import pytest
from localbench.client import LLMResponse
from localbench.config import ModelConfig,Settings
from localbench.quality import _run_one_task
from localbench.tasks import get_task
from localbench.v3.self_grade import V3_CHANNEL_A_SYSTEM,V3_SELF_GRADE_SYSTEM


class FakeClient:
    def __init__(self):self.events=[]
    def reset_context(self):
        self.events.append('reset')
        return {'slots_erase_confirmed':True,'slots_total':1,'slots_erased':1}
    def chat(self,model,messages,**kwargs):
        system=messages[0]['content']
        if system==V3_CHANNEL_A_SYSTEM:
            name='A';text=json.dumps({'wynik':'odpowiedz','pewnosc':.9})
        elif system==V3_SELF_GRADE_SYSTEM:
            name='self';text=json.dumps({'ocena_1':85,'ocena_2':80,'ocena_3':10})
        else:name='B';text='odpowiedz'
        self.events.append(name)
        return LLMResponse(text=text,wall_s=.01)


@pytest.mark.parametrize('enabled,per_task,concurrency,events',[
    (False,False,1,['B']),
    (False,True,1,['reset','B']),
    (True,False,1,['B','reset','A','reset','self','reset']),
    (True,True,1,['reset','B','reset','A','reset','self','reset']),
    (True,False,2,['B','A','self']),
    (True,True,2,['B','A','self']),
])
def test_reset_per_task_nie_jest_globalnym_przelacznikiem(monkeypatch,enabled,per_task,concurrency,events):
    monkeypatch.setenv('LOCALBENCH_V3','1' if enabled else '0')
    c=FakeClient();settings=Settings(reset_context_per_task=per_task)
    rec=_run_one_task(c,ModelConfig(name='fikcyjny'),settings,get_task('wiedza-stolice'),
                      cs_compile=False,max_tokens_cap=2400,concurrency=concurrency)
    assert c.events==events
    assert rec['context_cleared'] is bool(per_task and concurrency==1)
    assert rec['v3_enabled'] is enabled
    assert not rec.get('error')
