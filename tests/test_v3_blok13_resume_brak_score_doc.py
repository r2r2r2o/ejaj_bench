"""Ostrzeżenie o semantyce resume; fikcyjne pliki, bez modeli/evaluatorów."""
from argparse import Namespace
import json
from pathlib import Path

from localbench import cli
from localbench.v3.score_audit import audit_score_quality


def test_stary_audyt_wykrywa_brak_score_a_resume_go_odrzuca(tmp_path, monkeypatch, capsys):
    import localbench.sandbox_stamp as stamp
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    monkeypatch.setattr(stamp, 'ensure_sandbox_status', lambda *_: None)
    base={'models':[{'name':'synthetic-model','quality':{'run_spec_id':'fake-id','planned_keys':['k'],'tasks':[{'key':'k','domain':'x','level':1,'error':True}]}}]}
    patch={'models':[{'name':'synthetic-model','quality':{'run_spec_id':'fake-id','planned_keys':['k'],'tasks':[{'key':'k','domain':'x','level':1}]}}]}
    bp=tmp_path/'base.json';pp=tmp_path/'patch.json';out=tmp_path/'out.json'
    bp.write_text(json.dumps(base),encoding='utf8');pp.write_text(json.dumps(patch),encoding='utf8')
    args=Namespace(base=str(bp),patch=[str(pp)],out=str(out),report=None,allow_legacy=True)
    assert cli.cmd_resume(args)==2 and not out.exists()
    assert 'score' in capsys.readouterr().out
    diagnostic=audit_score_quality(patch)
    assert diagnostic['status']=='ostrzezenia'
    assert diagnostic['score']['bez_sygnalu_bledu']['brak']==1


def test_resume_opis_wskazuje_walidacje_score():
    doc=(cli.cmd_resume.__doc__ or '').lower()
    assert 'liczbowego `score`' in doc and '`error`' in doc
    text=(Path(__file__).resolve().parents[1]/'README.md').read_text(encoding='utf8').lower()
    assert 'liczbę `score` w zakresie 0–1' in text
