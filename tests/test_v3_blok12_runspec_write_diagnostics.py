"""Informacja o zwrocie zapisu RunSpec; bez walidacji trwałości i autentyczności."""
from localbench import quality
from localbench.config import ModelConfig,Settings
from localbench.scheduling import Plan


def fake_task(client,model,settings,task,**kwargs):
    return {'key':task.key,'level':task.level,'domain':task.domain,'score':.75,'detail':'syntetyczny'}


def run(monkeypatch,outdir):
    monkeypatch.setenv('LOCALBENCH_V3','0')
    monkeypatch.setattr(quality,'_run_one_task',fake_task)
    return quality.run_quality(object(),ModelConfig(name='mock'),Settings(),
        keys=['mat-godzina'],progress=False,shuffle=False,runspec_dir=outdir)


def test_old_positional_plan_constructor_still_works():
    p=Plan([],None,None,{},None,0)
    assert p.runspec_zapis_ok is None


def test_old_injected_plan_without_diagnostic_remains_usable(monkeypatch):
    from types import SimpleNamespace
    from localbench import scheduling
    original=scheduling.przygotuj_plan
    def legacy_plan(**kw):
        p=original(**kw)
        return SimpleNamespace(**{k:v for k,v in vars(p).items() if k!='runspec_zapis_ok'})
    monkeypatch.setattr(scheduling,'przygotuj_plan',legacy_plan)
    r=run(monkeypatch,None)
    assert r['runspec_zapis_ok'] is None and r['tasks'][0]['score']==.75


def test_disabled_write_is_unknown_not_success(monkeypatch):
    r=run(monkeypatch,None)
    assert r['runspec_zapis_ok'] is None and r['runspec_path'] is None
    assert r['tasks'][0]['score']==.75


def test_successful_write_reports_only_return_value(monkeypatch,tmp_path):
    r=run(monkeypatch,str(tmp_path))
    assert r['runspec_zapis_ok'] is True and r['tasks'][0]['score']==.75
    from pathlib import Path
    assert Path(r['runspec_path']).is_file()


def test_oserror_is_reported_without_changing_scoring(monkeypatch,tmp_path):
    p=tmp_path/'file';p.write_text('not a directory')
    r=run(monkeypatch,str(p))
    assert r['runspec_zapis_ok'] is False and r['tasks'][0]['score']==.75
