"""B122: osobne liczniki danych score; nie mierzą trafności ani nie zmieniają score."""
import json
import subprocess
import sys
from copy import deepcopy
from pathlib import Path
import pytest

from localbench.v3.score_audit import audit_score_quality


def doc(rows):
    return {'models':[{'name':'NAZWA_SEKRET','quality':{'tasks':rows}}]}


def row(k, score=0, **kw):
    return {'key':k,'score':score,**kw}


def test_rozdziela_brak_zero_typy_i_bledy_bez_zmiany_wejscia():
    rows=[{'key':'tajny-brak'},row('null',None),row('true',True),row('inny',[]),
          row('nienum','nope'),row('nan',float('nan')),row('inf','Infinity'),
          row('negative',-.1),row('over',2),row('zero',0),row('one',1.0),
          row('string','0.5'),row('comma','0,5'),row('err',0,error='SEKRET_ERROR'),
          row('pominiety',0,detail='POMINIĘTO: INFRASTRUKTURA: SEKRET_DETAIL'),
          row('errnull',None,error=True)]
    d=doc(rows);before=deepcopy(d);r=audit_score_quality(d)
    assert d==before and r['status']=='ostrzezenia' and not r['niepelne_dane']
    n=r['score']['bez_sygnalu_bledu'];e=r['score']['z_sygnalem_bledu']
    assert n=={'brak':1,'null':1,'bool':1,'inny_typ':1,'tekst_nienumeryczny':1,
               'niefinitywny':2,'poza_zakresem':2,'liczba_w_zakresie':3,
               'tekst_float_w_zakresie':1,'tekst_przecinek_w_zakresie':1}
    assert e['null']==1 and e['liczba_w_zakresie']==1 and sum(e.values())==2
    assert r['sygnaly']['pominiecia_bez_error']==1
    assert all(x not in json.dumps(r,ensure_ascii=False) for x in ('NAZWA_SEKRET','tajny-brak','SEKRET_ERROR','SEKRET_DETAIL'))


def test_brak_struktury_i_pustka_to_nie_sukces():
    for d in (None,{}, {'models':[]},{'models':[{}]},doc([]),doc([None])):
        r=audit_score_quality(d)
        assert r['niepelne_dane'] and r['status']!='brak_wykrytych_ostrzezen'


def test_klucze_i_duplikaty_per_model_podliczane_bez_ujawnienia():
    a=[row('sekret',0),row('sekret',1),row('inny',.7),{'key':None,'score':.3}]
    b=[row('sekret',1)]  # identyczny klucz w innym modelu NIE jest duplikatem
    d={'models':[{'quality':{'tasks':a}},{'quality':{'tasks':b}}]}
    r=audit_score_quality(d)
    assert r['sygnaly']['bledne_klucze']==1 and r['sygnaly']['duplikaty_klucze']==1
    assert r['status']=='ostrzezenia' and 'sekret' not in json.dumps(r)


def test_niepelne_dane_i_ostrzezenia_nie_gubia_sie():
    d={'models':[{'quality':{'tasks':[row('k',True)]}},None]}
    r=audit_score_quality(d);assert r['status']=='ostrzezenia' and r['niepelne_dane']


def test_poprawny_score_nie_dowodzi_jakosci():
    r=audit_score_quality(doc([row('k',0),row('z',1),row('txt','0.5')]))
    assert r['status']=='brak_wykrytych_ostrzezen' and not r['niepelne_dane']
    assert 'nie dowodzi' in r['ograniczenie'].lower()


def test_same_bledy_nie_powinny_zwracac_braku_ostrzezen():
    r=audit_score_quality(doc([row('k',0,error=True)]))
    assert r['status']=='ostrzezenia' and r['sygnaly']['rekordy_error']==1
    assert r['score']['z_sygnalem_bledu']['liczba_w_zakresie']==1


CLI=Path(__file__).resolve().parents[1]/'tools'/'audyt_score_wynikow.py'

def run(path):
    return subprocess.run([sys.executable,str(CLI),str(path)],capture_output=True,text=True,timeout=15)


def test_cli_stale_json_i_1e400_rozroznione(tmp_path):
    p=tmp_path/'input.json';p.write_text('{"models":[{"quality":{"tasks":[{"key":"x","score":NaN},{"key":"y","score":1e400}]}}]}')
    proc=run(p);assert proc.returncode==1
    d=json.loads(proc.stdout);assert d['niestandardowe_stale_json']==1 and d['score']['bez_sygnalu_bledu']['niefinitywny']==2


@pytest.mark.parametrize('raw',[b'{"models":[],"models":[]}',b'\xff',b'{bad'])
def test_cli_bledy_bez_sciezki_i_zawartosci(tmp_path,raw):
    p=tmp_path/'FIKCYJNY_SEKRET_SCIEZKA.json';p.write_bytes(raw);r=run(p)
    assert r.returncode==2 and 'FIKCYJNY_SEKRET_SCIEZKA' not in r.stdout+r.stderr
    assert json.loads(r.stdout)['status']=='nieznany'


def test_cli_dane_i_exit_0_bez_wrazliwych_tresci(tmp_path):
    p=tmp_path/'x.json';p.write_text(json.dumps(doc([row('SEKRET_KLUCZ',0,answer='SEKRET_ODPOWIEDZ')])));r=run(p)
    assert r.returncode==0 and json.loads(r.stdout)['status']=='brak_wykrytych_ostrzezen'
    assert 'SEKRET' not in r.stdout+r.stderr


def test_cli_przekroczony_rozmiar_bez_sciezki(tmp_path):
    p=tmp_path/'SEKRET_WIELKI';p.write_bytes(b' '*((20*1024*1024)+1));r=run(p)
    assert r.returncode==2 and 'SEKRET' not in r.stdout+r.stderr


def test_duplikat_z_sekretem_nie_jest_odbijany(tmp_path):
    p=tmp_path/'x.json';p.write_text('{"models":[],"SEKRET_KLUCZ":0,"SEKRET_KLUCZ":1}')
    r=run(p);assert r.returncode==2 and 'SEKRET_KLUCZ' not in r.stdout+r.stderr


def test_cli_pusty_i_niepelny_nie_moga_zakonczyc_sie_zerem(tmp_path):
    p=tmp_path/'x.json'
    for data in ({'models':[]},doc([]),doc([None])):
        p.write_text(json.dumps(data));r=run(p)
        assert r.returncode==2 and json.loads(r.stdout)['niepelne_dane']


def test_cli_priorytet_ostrzezen_przy_niepelnych_danych(tmp_path):
    p=tmp_path/'x.json'
    p.write_text(json.dumps({'models':[{'quality':{'tasks':[row('x',True)]}},None]}))
    r=run(p);data=json.loads(r.stdout)
    assert r.returncode==1 and data['status']=='ostrzezenia' and data['niepelne_dane'] is True
    p.write_text('{"models":[],"other":NaN}')
    r=run(p);data=json.loads(r.stdout)
    assert r.returncode==1 and data['status']=='ostrzezenia' and data['niepelne_dane'] is True


def test_skrajne_wartosci_i_calkowity_podzial_rekordow():
    rows=[row('a',10**400),row('b',-10**400),row('c','1e400'),row('d','NaN'),
          row('e','0,5'),row('f','0.5'),row('g',0),row('h',1)]
    r=audit_score_quality(doc(rows));n=r['score']['bez_sygnalu_bledu']
    assert n['poza_zakresem']==2 and n['niefinitywny']==2
    assert n['tekst_przecinek_w_zakresie']==1 and n['tekst_float_w_zakresie']==1
    assert n['liczba_w_zakresie']==2 and sum(n.values())==len(rows)


def test_struktura_mieszana_nie_ukrywa_ostrzezen():
    d={'models':[{'quality':{'tasks':[row('x',-1)]}}, {'quality':{'tasks':[]}}]}
    r=audit_score_quality(d)
    assert r['status']=='ostrzezenia' and r['niepelne_dane'] and r['sygnaly']['puste_listy_tasks']==1
