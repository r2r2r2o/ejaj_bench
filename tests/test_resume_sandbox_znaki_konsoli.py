"""Obce status_id nie jest interpretowane jako surowe kody sterujące konsoli."""
import json
from copy import deepcopy
from localbench import cli, sandbox_stamp


def _doc(sid):
    return {'meta': {'sandbox_status': {'status_id':sid}}, 'models': [{'name':'m',
        'quality': {'run_spec_id':'fake-id','planned_keys':['t'],'tasks':[{'key':'t','score':1.0,'level':1,'domain':'fake'}]}}]}


def _run(tmp_path,monkeypatch,capsys,base,patch,suppress=False):
    a,b,out = tmp_path/'base.json',tmp_path/'patch.json',tmp_path/'out.json'
    a.write_text(json.dumps(base,ensure_ascii=True)); b.write_text(json.dumps(patch,ensure_ascii=True))
    monkeypatch.setattr(cli,'_odswiez_wersje_zestawu',lambda *_:None)
    if suppress: monkeypatch.setattr(sandbox_stamp,'status_id_z_dokumentu',lambda _:None)
    rc=cli.main(['resume',str(a),str(b),'--out',str(out),'--allow-legacy'])
    text=capsys.readouterr().out
    return rc,json.loads(out.read_text()),text


def test_kontrolne_znaki_id_nie_trafiaja_do_konsoli(tmp_path,monkeypatch,capsys):
    base=_doc('safe-base'); patch=_doc('fake\x1b[2J\r\ninjected')
    with monkeypatch.context() as m:
        old_rc, old_result, _ = _run(tmp_path,m,capsys,base,patch,suppress=True)
    with monkeypatch.context() as m:
        rc,result,text=_run(tmp_path,m,capsys,base,patch)
    assert old_rc==rc==0 and old_result==result
    assert '\x1b' not in text and '\r' not in text
    assert "\\x1b" in text and "\\r\\n" in text
    assert "'safe-base'" in text


def test_typowy_id_pokazany_jako_deklaracja(tmp_path,monkeypatch,capsys):
    rc,_,text=_run(tmp_path,monkeypatch,capsys,_doc('base-id'),_doc('patch-id'))
    assert rc==0 and "'base-id'" in text and "'patch-id'" in text
