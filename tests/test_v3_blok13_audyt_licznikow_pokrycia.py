"""Fikcyjne dane: jedynie deklaracje liczników i pola coverage_pct."""
from copy import deepcopy
from fractions import Fraction
import json
import subprocess
import sys

import pytest
from localbench.v3.coverage_counter_audit import audit_coverage_counters


@pytest.fixture(autouse=True)
def enable_v3(monkeypatch):
    monkeypatch.setenv('LOCALBENCH_V3', '1')


def document(answered=9, expected=10, coverage=90.0):
    return {'models':[{'name':'FAKE_PRIVATE_MODEL', 'quality': {
        'answered_tasks':answered, 'expected_tasks':expected,
        'coverage_pct':coverage, 'tasks':[{'key':'FAKE_PRIVATE_KEY'}]}}]}


def test_prawidlowa_granica_i_bez_zmiany_wejscia():
    d=document(); before=deepcopy(d);r=audit_coverage_counters(d)
    assert d==before
    assert r['status']=='ograniczony' and not r['niepelne_dane']
    assert r['liczniki']['porownane']==1
    assert r['liczniki']['rozny_prog']==0
    assert 'FAKE_PRIVATE' not in json.dumps(r)
    assert 'deklarac' in r['uwaga'].lower()


def test_zaokraglenie_moze_zmienic_warunkowy_prog():
    r=audit_coverage_counters(document(1808,2009,90.0))
    assert r['status']=='sygnaly'
    assert r['liczniki']['rozny_prog']==1
    assert r['liczniki']['rozny_prog_po_round']==1
    assert r['liczniki']['rozne_coverage']==0


@pytest.mark.parametrize('k,expected,pct', [(1607,1786,89.98),(1608,1786,90.03),
                                           (89,100,89.0),(90,100,90.0),(0,1,0.0)])
def test_granice_bez_falszywego_sygnalu(k,expected,pct):
    r=audit_coverage_counters(document(k,expected,pct))
    assert r['status']=='ograniczony' and r['liczniki']['rozny_prog']==0


def test_bledny_procent_a_roznica_progu_nie_jest_obwiniana_o_round():
    r=audit_coverage_counters(document(80,100,95.0))
    assert r['status']=='sygnaly'
    assert r['liczniki']['rozne_coverage']==1 and r['liczniki']['rozny_prog']==1
    assert r['liczniki']['rozny_prog_po_round']==0


@pytest.mark.parametrize('field,val', [('answered_tasks',True),('answered_tasks','1'),
   ('answered_tasks',1.0),('answered_tasks',-1),('answered_tasks',10000001),
   ('expected_tasks',False),('expected_tasks',float('nan')),('expected_tasks',-1),
   ('coverage_pct',True),('coverage_pct','90'),('coverage_pct',-1),
   ('coverage_pct',101),('coverage_pct',10**400),('coverage_pct',float('nan')),
   ('coverage_pct',float('inf'))])
def test_wadliwe_pole_jest_sygnalem_i_nie_daje_porownania(field,val):
    d=document();d['models'][0]['quality'][field]=val;r=audit_coverage_counters(d)
    assert r['status']=='sygnaly' and r['liczniki']['bledne_pola']==1
    assert r['liczniki']['porownane']==0


@pytest.mark.parametrize('field', ['answered_tasks','expected_tasks','coverage_pct'])
def test_brak_pola_nie_staje_sie_zerem(field):
    d=document();del d['models'][0]['quality'][field]
    r=audit_coverage_counters(d)
    assert r['status']=='niepelne_dane' and r['niepelne_dane']
    assert r['liczniki']['brak_pol']==1 and r['liczniki']['porownane']==0


def test_zerowy_mianownik_oraz_wiecej_od_mianownika():
    a=audit_coverage_counters(document(0,0,0))
    assert a['status']=='niepelne_dane' and a['liczniki']['zerowy_mianownik']==1
    assert a['liczniki']['porownane']==0
    b=audit_coverage_counters(document(1,0,0))
    assert b['status']=='sygnaly' and b['niepelne_dane']
    assert b['liczniki']['licznik_wiekszy_od_mianownika']==1
    assert b['liczniki']['porownane']==0


def test_mieszany_sygnal_i_niepelnosc():
    d={'models':[document(80,100,95)['models'][0],{'quality':{}},None]}
    r=audit_coverage_counters(d)
    assert r['status']=='sygnaly' and r['niepelne_dane']
    assert r['liczniki']['rozny_prog']==1 and r['liczniki']['brak_pol']==3
    assert r['liczniki']['modele_nieobiektowe']==1


@pytest.mark.parametrize('doc', [{}, {'models':[]}, {'models':[{}]}, {'models':[None]}])
def test_niepelne_struktury(doc):
    assert audit_coverage_counters(doc)['status']=='niepelne_dane'


def test_limit():
    with pytest.raises(ValueError,match='limit modeli'):
        audit_coverage_counters({'models':[None]*129})


def test_oracle_ulamkow_dla_malego_przekroju():
    for n in range(1,60):
        for k in range(n+1):
            pct=round(100.0*k/n,2)
            result=audit_coverage_counters(document(k,n,pct))
            different=(Fraction(k,n)>=Fraction(9,10)) != (pct>=90)
            assert result['liczniki']['rozny_prog']==int(different)
            assert result['liczniki']['rozne_coverage']==0


def test_rzeczywisty_summarize_na_fikcyjnych_rekordach():
    from localbench.scoring import summarize
    rows=[{'key':str(i),'level':1,'score':1,'error':False} for i in range(1808)]
    q=summarize(rows,planned=2009)
    result=audit_coverage_counters({'models':[{'quality':q}]})
    assert result['liczniki']['rozny_prog']==1
    assert result['liczniki']['rozny_prog_po_round']==1
    assert result['liczniki']['rozne_coverage']==0


def test_brak_sygnalu_nie_dowodzi_planu_i_wykonania():
    d=document(9,10,90)
    # Te sprzeczne pola i fikcyjne wyniki są całkowicie poza zakresem audytu.
    d['models'][0]['quality']['planned_keys']=['one']
    assert audit_coverage_counters(d)['status']=='ograniczony'


def test_cli_bledne_argumenty_bez_tresci_argumentu():
    proc=subprocess.run([sys.executable,'tools/audyt_licznikow_pokrycia.py',
                         '--FAKE_PRIVATE_OPTION'],capture_output=True,text=True)
    assert proc.returncode==2 and json.loads(proc.stdout)['status']=='nieznany'
    assert 'FAKE_PRIVATE' not in proc.stdout+proc.stderr


def test_cli_kody_nie_odbija_nazw_i_sciezki(tmp_path):
    path=tmp_path/'FAKE_PRIVATE_PATH.json'
    for mode,expected in [('good',0),('warning',1),('missing',2)]:
        d=document(1808,2009,90.0) if mode=='warning' else document()
        if mode=='missing':del d['models'][0]['quality']['expected_tasks']
        path.write_text(json.dumps(d),encoding='utf8')
        proc=subprocess.run([sys.executable,'tools/audyt_licznikow_pokrycia.py',str(path)],capture_output=True,text=True)
        assert proc.returncode==expected
        assert 'FAKE_PRIVATE' not in proc.stdout+proc.stderr
        assert json.loads(proc.stdout)['status'] in ('ograniczony','sygnaly','niepelne_dane')


def test_cli_odrzuca_duplikaty_i_nan_bez_odbicia(tmp_path):
    path=tmp_path/'FAKE_PRIVATE_PATH.json'
    for text in ['{"FAKE_PRIVATE":1,"FAKE_PRIVATE":2}', '{"poza":NaN}']:
        path.write_text(text,encoding='utf8')
        p=subprocess.run([sys.executable,'tools/audyt_licznikow_pokrycia.py',str(path)],capture_output=True,text=True)
        assert p.returncode==2 and json.loads(p.stdout)['status']=='nieznany'
        assert 'FAKE_PRIVATE' not in p.stdout+p.stderr
