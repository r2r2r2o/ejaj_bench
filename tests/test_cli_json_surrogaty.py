"""Lone surogates w JSON: odmowa przed wyjściami; para Unicode pozostaje."""
import json
import subprocess
import sys
import pytest
from localbench import cli
from proc_zegar import zegar


def doc():
    return {'models':[{'name':'fake','quality':{'run_spec_id':'fake-id','planned_keys':['fake'],'tasks':[{'key':'fake','score':1.,
            'level':1,'domain':'fake','answer':'ok'}]}}]}


@pytest.mark.parametrize('surogate',['\ud800','\udfff'])
@pytest.mark.parametrize('where',['key','value'])
@pytest.mark.parametrize('mode',['report','answers','resume-base','resume-patch','merge-first','merge-second'])
def test_surogat_w_dowolnym_polu_blokuje_zapis(mode,where,surogate,tmp_path,monkeypatch,capsys):
    valid=doc(); invalid=doc(); invalid['unused'] = {surogate:'ok'} if where=='key' else {'x':surogate}
    a,b = tmp_path/'valid.json',tmp_path/'invalid.json'
    a.write_text(json.dumps(valid,ensure_ascii=True)); b.write_text(json.dumps(invalid,ensure_ascii=True))
    before=(a.read_bytes(),b.read_bytes())
    out, extra=tmp_path/'out.md',tmp_path/'extra.json'
    out.write_text('MD_SENTINEL');extra.write_text('EXTRA_SENTINEL')
    monkeypatch.setattr(cli,'_odswiez_wersje_zestawu',lambda *_:None)
    if mode=='report': cmd=['report',str(b),'--out',str(out)]
    elif mode=='answers': cmd=['answers',str(b),'--out',str(out),'--csv',str(extra)]
    elif mode=='resume-base': cmd=['resume',str(b),str(a),'--out',str(extra),'--allow-legacy']
    elif mode=='resume-patch': cmd=['resume',str(a),str(b),'--out',str(extra),'--allow-legacy']
    elif mode=='merge-first': cmd=['merge',str(b),str(a),'--allow-legacy','--out',str(out),'--json-out',str(extra)]
    else: cmd=['merge',str(a),str(b),'--allow-legacy','--out',str(out),'--json-out',str(extra)]
    rc=cli.main(cmd);text=capsys.readouterr().out
    assert rc==2 and str(b) in text and 'surogat' in text.lower()
    assert (a.read_bytes(),b.read_bytes())==before
    assert out.read_text()=='MD_SENTINEL' and extra.read_text()=='EXTRA_SENTINEL'


def test_poprawna_para_surogatow_i_polskie_znaki_pozostaja(tmp_path):
    source=tmp_path/'good.json'; source.write_text('{"text":"\\ud83d\\ude00 zażółć"}',encoding='utf8')
    assert cli._wczytaj_json(str(source)) == {'text':'😀 zażółć'}


def test_prawdziwy_cli_odmawia_bez_tracebacku(tmp_path):
    d=doc(); d['models'][0]['quality']['tasks'][0]['answer']='\ud800'
    source,out,csv=tmp_path/'in.json',tmp_path/'out.md',tmp_path/'out.csv'
    source.write_text(json.dumps(d,ensure_ascii=True))
    p=subprocess.run([sys.executable,'-m','localbench','answers',str(source),'--out',str(out),'--csv',str(csv)],capture_output=True,text=True,timeout=zegar(40))
    assert p.returncode==2 and str(source) in p.stdout and 'surogat' in p.stdout.lower()
    assert 'Traceback' not in p.stderr and not out.exists() and not csv.exists()


@pytest.mark.parametrize('escaped,expected', [('\\ud800\\udc00','\U00010000'),
                                            ('\\udbff\\udfff','\U0010ffff'),
                                            ('\\ud83d\\ude00','😀')])
def test_prawidlowe_pary_graniczne(escaped, expected, tmp_path):
    source=tmp_path/'good.json';source.write_text('{"k":"'+escaped+'"}')
    assert cli._wczytaj_json(str(source)) == {'k':expected}


@pytest.mark.parametrize('escaped', ['\\udc00\\ud800', '\\ud800\\ud800',
                                     'a\\udfffz', '\\udbff'])
def test_surogat_w_nietypowym_napisie(escaped, tmp_path):
    source=tmp_path/'bad.json';source.write_text('{"nested":[{"k":"'+escaped+'"}]}')
    with pytest.raises(ValueError, match='surogat'):
        cli._wczytaj_json(str(source))


def test_glebokie_zagniezdzenie_i_szeroka_lista_nie_gubia_skanowania(tmp_path):
    d = {'nested':[[[{'leaf': '\ud800'}]]], 'wide': list(range(20000))}
    path = tmp_path/'nested.json'; path.write_text(json.dumps(d,ensure_ascii=True))
    with pytest.raises(ValueError,match='surogat'):
        cli._wczytaj_json(str(path))
    d['nested'][0][0][0]['leaf'] = '😀'; path.write_text(json.dumps(d,ensure_ascii=True))
    assert cli._wczytaj_json(str(path)) == d
