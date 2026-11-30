"""Błędna struktura bazy lub łatki ma być odmową przed zapisaniem pliku."""
from argparse import Namespace
from copy import deepcopy
import json

import pytest
from localbench import cli


def base_doc():
    return {'models':[{'name':'synthetic','quality':{'run_spec_id':'fake-id','planned_keys':['a','b'],'tasks':[{'key':'a','domain':'x','level':1,'score':.5}]}}]}


def patch_doc():
    return {'models':[{'name':'synthetic','quality':{'run_spec_id':'fake-id','planned_keys':['a','b'],'tasks':[{'key':'b','domain':'x','level':1,'score':.5}]}}]}


@pytest.mark.parametrize('case',['quality_string','tasks_object','record_string','missing_key','key_list','name_list','patch_key_list','patch_name_list'])
def test_wadliwy_kontener_to_kontrolowana_odmowa_bez_zapisu(case,tmp_path,capsys):
    b,p=base_doc(),patch_doc()
    if case=='quality_string':b['models'][0]['quality']='bad'
    if case=='tasks_object':b['models'][0]['quality']['tasks']={'bad':1}
    if case=='record_string':b['models'][0]['quality']['tasks']=['bad']
    if case=='missing_key':b['models'][0]['quality']['tasks']=[{'score':0.5}]
    if case=='key_list':b['models'][0]['quality']['tasks']=[{'key':['FAKE_SECRET']}]
    if case=='name_list':b['models'][0]['name']=['FAKE_SECRET']
    if case=='patch_key_list':p['models'][0]['quality']['tasks']=[{'key':['FAKE_SECRET']}]
    if case=='patch_name_list':p['models'][0]['name']=['FAKE_SECRET']
    bp=tmp_path/'base.json';pp=tmp_path/'patch.json';out=tmp_path/'out.json'
    bp.write_text(json.dumps(b),encoding='utf8');pp.write_text(json.dumps(p),encoding='utf8')
    args=Namespace(base=str(bp),patch=[str(pp)],out=str(out),report=None,allow_legacy=True)
    assert cli.cmd_resume(args)==2
    captured=capsys.readouterr();assert 'FAKE_SECRET' not in captured.out+captured.err
    assert not out.exists()


def test_odmowa_nie_nadpisuje_istniejacego_pliku(tmp_path):
    b=base_doc();b['models'][0]['quality']['tasks']=[{'key':['broken']}]
    bp=tmp_path/'base.json';pp=tmp_path/'patch.json';out=tmp_path/'out.json'
    bp.write_text(json.dumps(b),encoding='utf8');pp.write_text(json.dumps(patch_doc()),encoding='utf8')
    out.write_text('FAKE_OLD_DATA',encoding='utf8')
    args=Namespace(base=str(bp),patch=[str(pp)],out=str(out),report=None,allow_legacy=True)
    assert cli.cmd_resume(args)==2 and out.read_text(encoding='utf8')=='FAKE_OLD_DATA'


def test_patch_bez_klucza_powoduje_odmowe(tmp_path,monkeypatch,capsys):
    import localbench.sandbox_stamp as stamp
    monkeypatch.setattr(cli,'_odswiez_wersje_zestawu',lambda *_:None)
    monkeypatch.setattr(stamp,'ensure_sandbox_status',lambda *_:None)
    b,p=base_doc(),patch_doc();p['models'][0]['quality']['tasks'].append({'score':1})
    bp=tmp_path/'base.json';pp=tmp_path/'patch.json';out=tmp_path/'out.json'
    bp.write_text(json.dumps(b),encoding='utf8');pp.write_text(json.dumps(p),encoding='utf8')
    args=Namespace(base=str(bp),patch=[str(pp)],out=str(out),report=None,allow_legacy=True)
    assert cli.cmd_resume(args)==2 and 'rekord bez' in capsys.readouterr().out
    assert not out.exists()
