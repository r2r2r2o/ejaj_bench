"""Opisowy status prób checkpointu; false nie zmienia score/rankingu."""
import json
from types import SimpleNamespace
from localbench import quality
from localbench.config import Settings,ModelConfig


def fake_task(client,model,settings,task,**kwargs):
    return {'key':task.key,'level':task.level,'domain':task.domain,
            'score':.75,'detail':'syntetyczny','answer':'B'}


def run(monkeypatch,path,concurrency=1):
    monkeypatch.setenv('LOCALBENCH_V3','0')
    monkeypatch.setattr(quality,'_run_one_task',fake_task)
    return quality.run_quality(object(),ModelConfig(name='mock'),Settings(),
        keys=['mat-godzina','mat-rownanie'],progress=False,shuffle=False,
        checkpoint_path=path,concurrency=concurrency)


def test_failed_then_successful_write_counts_both_attempts(monkeypatch,tmp_path):
    calls=[]
    def writer(*a,**kw):
        calls.append(True)
        return len(calls)>1
    monkeypatch.setattr(quality,'_zapisz_checkpoint',writer)
    out=run(monkeypatch,str(tmp_path/'test.json'))
    assert len(out['tasks'])==2 and all(t['score']==.75 for t in out['tasks'])
    d=out['checkpoint_diagnostyka']
    assert d['wlaczony'] is True and d['proby']==2 and d['nieudane']==1
    assert d['ostatni_zapis_ok'] is True
    assert 'tmp' not in json.dumps(d) and 'test.json' not in json.dumps(d)


def test_all_failed_and_parallel_are_not_claimed_success(monkeypatch,tmp_path):
    monkeypatch.setattr(quality,'_zapisz_checkpoint',lambda *a,**kw:False)
    out=run(monkeypatch,str(tmp_path/'test.json'),concurrency=2)
    assert out['checkpoint_diagnostyka']['proby']==2
    assert out['checkpoint_diagnostyka']['nieudane']==2
    assert out['checkpoint_diagnostyka']['ostatni_zapis_ok'] is False


def test_real_oserror_is_reported_as_failed_without_stopping_run(monkeypatch,tmp_path):
    parent=tmp_path/'ordinary-file';parent.write_text('not a directory')
    out=run(monkeypatch,str(parent/'ckpt.json'))
    assert len(out['tasks'])==2 and all(t['score']==.75 for t in out['tasks'])
    d=out['checkpoint_diagnostyka']
    assert (d['proby'],d['nieudane'],d['ostatni_zapis_ok'])==(2,2,False)
    assert not (parent/'ckpt.json').exists()


def test_disabled_checkpoint_is_not_success(monkeypatch):
    out=run(monkeypatch,None);d=out['checkpoint_diagnostyka']
    assert d['wlaczony'] is False and d['proby']==0 and d['nieudane']==0
    assert d['ostatni_zapis_ok'] is None


def test_actual_checkpoint_propagates_b_truncation_metadata(monkeypatch,tmp_path):
    monkeypatch.setenv('LOCALBENCH_V3','0')
    class Client:
        def reset_context(self):return {}
        def chat(self,*a,**kw):
            return SimpleNamespace(text='17:35 potem wyjasnienie',out_tokens=1,usage={},prompt_tokens=2,
                                   decode_tps=1.,prefill_tps=1.,ttft_s=.1,wall_s=.2,finish_reason='stop',reasoning='')
    path=tmp_path/'ckpt.json'
    out=quality.run_quality(Client(),ModelConfig(name='m'),Settings(answer_chars=5),
                            keys=['mat-godzina'],progress=False,shuffle=False,checkpoint_path=str(path))
    record=json.loads(path.read_text())['tasks'][0]
    assert out['checkpoint_diagnostyka']['ostatni_zapis_ok'] is True
    assert record['answer_original_chars']==len('17:35 potem wyjasnienie')
    assert record['answer_truncated'] is True and record['answer_truncation_limit']==5
    assert record['score']==1.0 and 'obcieto' in record['answer']
