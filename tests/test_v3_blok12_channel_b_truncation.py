"""Metadane ucięcia B są opisowe, nie deklarują utrwalenia checkpointu."""
from types import SimpleNamespace
import pytest
from localbench import quality
from localbench.config import ModelConfig,Settings
from localbench.tasks import get_task
from localbench.v3.layer import V3RunPolicy


def run(monkeypatch,text,limit,enabled):
    monkeypatch.setenv('LOCALBENCH_V3','1' if enabled else '0')
    seen=[]
    monkeypatch.setattr(V3RunPolicy,'run',lambda self,*a,**kw: {'v3_enabled':enabled,'channel_b_saved':True})
    monkeypatch.setattr(quality,'_evaluate',lambda task,answer,cs_compile=False:(seen.append(answer) or .75,'test'))
    class Client:
        def reset_context(self):return {}
        def chat(self,*a,**kw):
            return SimpleNamespace(text=text,out_tokens=1,usage={},prompt_tokens=2,decode_tps=1.,
                                   prefill_tps=1.,ttft_s=.1,wall_s=.2,finish_reason='stop',reasoning='')
    result=quality._run_one_task(Client(),ModelConfig(name='mock'),Settings(answer_chars=limit),
                                 get_task('wiedza-stolice'),cs_compile=False,max_tokens_cap=0)
    return result,seen


@pytest.mark.parametrize('enabled',[True,False])
@pytest.mark.parametrize('text,limit,expected_cut', [('abcde',5,False),('abcdef',5,True),('',5,False),('a'*6001,0,True)],
                         ids=['exact_limit','cut','empty','default_limit'])
def test_response_b_full_for_scoring_but_cut_in_output_is_explicit(monkeypatch,text,limit,expected_cut,enabled):
    r,seen=run(monkeypatch,text,limit,enabled)
    assert seen==[text] and r['score']==.75
    assert r['answer_original_chars']==len(text)
    assert r['answer_truncated'] is expected_cut
    assert r['answer_truncation_limit']==(limit or 6000)
    if expected_cut:assert '[obcieto' in r['answer'] and text not in r['answer']
    else:assert r['answer']==text


def test_none_response_has_unknown_original_length_not_empty_assertion(monkeypatch):
    r,seen=run(monkeypatch,None,5,False)
    assert seen==[None] and r['answer']==''
    assert r['answer_original_chars'] is None and r['answer_truncated'] is None


def test_true_layer_can_save_only_prefix_while_score_uses_full_synthetic_answer(monkeypatch):
    monkeypatch.setenv('LOCALBENCH_V3','1')
    answer='X'*6001+' 17:35'
    class Client:
        calls=0
        def reset_context(self):return {}
        def chat(self,*a,**kw):
            self.calls+=1
            text=[answer,'{"wynik":"17:35","pewnosc":1}',
                  '{"ocena_1":50,"ocena_2":50,"ocena_3":50}'][self.calls-1]
            return SimpleNamespace(text=text,out_tokens=1,usage={},prompt_tokens=2,decode_tps=1.,
                                   prefill_tps=1.,ttft_s=.1,wall_s=.2,finish_reason='stop',reasoning='')
    client=Client();task=get_task('mat-godzina')
    r=quality._run_one_task(client,ModelConfig(name='synthetic'),Settings(answer_chars=6000),
                            task,cs_compile=False,max_tokens_cap=0)
    assert client.calls==3 and r['score']==1 and r['channel_b_saved'] is True
    assert r['answer_original_chars']==len(answer) and r['answer_truncated']
    assert '17:35' not in r['answer'] and quality._evaluate(task,r['answer'],cs_compile=False)[0]==0
    assert r['channel_a_input_b_truncated'] is True
