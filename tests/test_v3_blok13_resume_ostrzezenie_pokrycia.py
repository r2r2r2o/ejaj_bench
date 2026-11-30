"""Następca testu samego ostrzeżenia: jawna korekta pokrycia względem planu."""
import json
from types import SimpleNamespace
import pytest
from localbench import cli


def doc(plan,n=2):
    records=[{'key':f't{i}','domain':'fake','level':1,'score':1.,'detail':'fake','error':False} for i in range(n)]
    q={'run_spec_id':'fake-id','tasks':records,'states':{r['key']:'scored' for r in records}}
    if plan is not None:q['planned_keys']=plan
    return {'models':[{'name':'fake','quality':q}]}


def run(tmp_path,capsys,d):
    base=tmp_path/'base.json';patch=tmp_path/'patch.json';out=tmp_path/'out.json'
    base.write_text(json.dumps(d));patch.write_text(json.dumps(d))
    rc=cli.cmd_resume(SimpleNamespace(base=str(base),patch=[str(patch)],out=str(out),report=None,allow_legacy=False))
    console=capsys.readouterr().out
    return rc,json.loads(out.read_text())['models'][0]['quality'] if out.exists() else None,console


def test_mianownik_planu_i_brak_ujawnienia_kluczy(tmp_path,capsys):
    secret='synthetic-sensitive-identifier'
    rc,q,output=run(tmp_path,capsys,doc(['t0','t1','t2','t3','t4',secret]))
    assert rc==0 and q['expected_tasks']==6 and q['coverage_pct']==33.33
    assert q['coverage_policy']['version']=='declared-plan-v1' and secret not in output


@pytest.mark.parametrize('plan', [None,['t0','t0'],['t0',None],[]])
def test_niepoprawny_plan_odmowa(tmp_path,capsys,plan):
    rc,q,output=run(tmp_path,capsys,doc(plan))
    assert rc==2 and q is None and 'BŁĄD' in output


def test_pelny_plan_daje_pelne_pokrycie(tmp_path,capsys):
    rc,q,_=run(tmp_path,capsys,doc(['t0','t1']))
    assert rc==0 and q['coverage_pct']==100.0
