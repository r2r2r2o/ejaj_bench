"""B138: wyłącznie opt-in, zbiorcza diagnostyka poziomu w fikcyjnych danych."""
import json
import subprocess
import sys
from pathlib import Path

import pytest
from localbench.v3.level_audit import audit_level_quality

CLI=Path(__file__).resolve().parents[1]/'tools'/'audyt_poziom_wynikow.py'


def doc(rows):
    return {'models':[{'name':'SEKRET_MODEL','quality':{'tasks':rows}}]}


@pytest.mark.parametrize('raw,category,v3,weight_error',[
    (1,'liczba_calkowita_w_zakresie',True,False),
    (2.0,'liczba_calkowita_w_zakresie',True,False),
    (' 3 ','tekst_calkowity_w_zakresie',True,False),
    (None,'null',False,False), (True,'bool',False,False),
    (1.9,'liczba_ulamkowa',False,False), ('2.0','tekst_numeryczny_nie_int',False,False),
    ('2e0','tekst_numeryczny_nie_int',False,False),
    ('nan','niefinitywny',False,False), (float('inf'),'niefinitywny',False,True),
    (float('nan'),'niefinitywny',False,False), (7,'poza_zakresem',False,False),
    (0,'poza_zakresem',False,False), ('x','tekst_nienumeryczny',False,False),
    ([], 'inny_typ',False,False),
])
def test_celowane_kategorie(raw,category,v3,weight_error):
    row={'key':'SEKRET_TASK','score':.5,'level':raw}
    result=audit_level_quality(doc([row]));stats=result['poziom']['bez_sygnalu_bledu']
    assert stats[category]==1 and sum(stats.values())==1
    assert result['sygnaly']['poziom_v3_poprawny']==int(v3)
    assert result['sygnaly']['weight_factor_wyjatek']==int(weight_error)
    assert result['status']==('brak_wykrytych_ostrzezen' if v3 else 'ostrzezenia')
    assert 'SEKRET' not in json.dumps(result,ensure_ascii=False)


def test_brak_i_rekord_error_sa_oddzielne():
    result=audit_level_quality(doc([{'key':'fake','score':1},
                                    {'key':'fake2','error':True,'level':1}]))
    assert result['poziom']['bez_sygnalu_bledu']['brak']==1
    assert result['poziom']['z_sygnalem_bledu']['liczba_calkowita_w_zakresie']==1
    assert result['sygnaly']['rekordy_error']==1 and result['status']=='ostrzezenia'


@pytest.mark.parametrize('data',[None,[],{}, {'models':[]}, {'models':[None]},
                                {'models':[{'quality':{'tasks':[]}}]},
                                {'models':[{'quality':{'tasks':[None]}}]}])
def test_incomplete_data_is_not_success(data):
    assert audit_level_quality(data)['status']=='niepelne_dane'


def _run(path):return subprocess.run([sys.executable,str(CLI),str(path)],capture_output=True,text=True,timeout=20)


def test_cli_three_statuses_and_nonfinite_syntax(tmp_path):
    path=tmp_path/'SEKRET_SCIEZKA'
    path.write_text(json.dumps(doc([{'key':'SEKRET','level':2,'score':1}])));r=_run(path)
    assert r.returncode==0 and json.loads(r.stdout)['status']=='brak_wykrytych_ostrzezen'
    path.write_text('{"models":[{"quality":{"tasks":[{"key":"SEKRET","score":1,"level":1e400}]}}]}');r=_run(path)
    assert r.returncode==1 and json.loads(r.stdout)['poziom']['bez_sygnalu_bledu']['niefinitywny']==1
    assert json.loads(r.stdout)['sygnaly']['weight_factor_wyjatek']==1
    assert 'SEKRET' not in r.stdout+r.stderr
    path.write_text('{"models":[]}');r=_run(path)
    assert r.returncode==2 and json.loads(r.stdout)['status']=='niepelne_dane'
    path.write_text('{"x":1,"x":2}');r=_run(path)
    assert r.returncode==2 and json.loads(r.stdout)['status']=='nieznany' and 'SEKRET' not in r.stdout+r.stderr


def test_cli_unexpected_argument_does_not_echo_user_input(tmp_path):
    path=tmp_path/'file';path.write_text('{}')
    r=subprocess.run([sys.executable,str(CLI),str(path),'--SEKRET'],capture_output=True,text=True,timeout=20)
    assert r.returncode==2 and json.loads(r.stdout)['status']=='nieznany'
    assert 'SEKRET' not in r.stdout+r.stderr


def test_cli_constants_and_size_limit(tmp_path):
    path=tmp_path/'SEKRET_SCIEZKA'
    path.write_text('{"models":[{"quality":{"tasks":[{"level":NaN}]}}]}');r=_run(path)
    assert r.returncode==1 and json.loads(r.stdout)['niestandardowe_stale_json']==1
    path.write_bytes(b' '*((20*1024*1024)+1));r=_run(path)
    assert r.returncode==2 and json.loads(r.stdout)['status']=='nieznany' and 'SEKRET' not in r.stdout+r.stderr
