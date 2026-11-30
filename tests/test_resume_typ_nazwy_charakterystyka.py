"""Kontrakt typów nazw: stare pojedyncze wyjątki nie omijają walidacji."""
import json
import pytest
from localbench import cli


def doc(name):
    return {'models':[{'name':name,'quality':{'run_spec_id':'synthetic-id',
        'planned_keys':['x'],'tasks':[{'key':'x','score':1,'level':1,'domain':'fake'}]}}]}


@pytest.mark.parametrize('base_name,patch_name', [(1,'1'),('1',1),(1,True),(True,1),([], '1')])
def test_nietekstowe_nazwy_odrzucone_przed_zapisem(tmp_path,capsys,base_name,patch_name):
    base,patch,out=tmp_path/'base.json',tmp_path/'patch.json',tmp_path/'out.json'
    base.write_text(json.dumps(doc(base_name)));patch.write_text(json.dumps(doc(patch_name)))
    out.write_text('sentinel')
    rc=cli.main(['resume',str(base),str(patch),'--out',str(out),'--allow-legacy'])
    assert rc==2 and 'nazwa modelu' in capsys.readouterr().out and out.read_text()=='sentinel'


def test_rowne_tekstowe_nazwy_dopuszczone(tmp_path,monkeypatch,capsys):
    from localbench import sandbox_stamp
    base,patch,out=tmp_path/'base.json',tmp_path/'patch.json',tmp_path/'out.json'
    base.write_text(json.dumps(doc('1')));patch.write_text(json.dumps(doc('1')))
    monkeypatch.setattr(cli,'_odswiez_wersje_zestawu',lambda *_:None)
    monkeypatch.setattr(sandbox_stamp,'ensure_sandbox_status',lambda *_:None)
    assert cli.main(['resume',str(base),str(patch),'--out',str(out)])==0
    assert 'nazwa modelu' not in capsys.readouterr().out.lower()


def test_pomocnik_sygnalizuje_tylko_rozne_typy_rowne_i_zakres(capsys):
    from localbench.cli_types import _ostrzez_rozne_typy_rownych_nazw as warn
    for a,b,check,expected in [(1,True,True,True),('1',1,True,False),
                               (1,1,True,False),(1,True,False,False),
                               (1,1.0,True,True),('a','a',True,False)]:
        warn(a,b,check)
        assert ('typy nazw modeli' in capsys.readouterr().out) is expected
