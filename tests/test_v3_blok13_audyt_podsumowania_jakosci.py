"""Opt-in audyt wybranych deklaracji jakości; dane wyłącznie fikcyjne."""
from copy import deepcopy
import json
import subprocess
import sys

import pytest
from localbench.scoring import summarize
from localbench.v3.quality_summary_audit import audit_quality_summary


def doc(rows):
    q = summarize(rows)
    return {"models": [{"name": "FAKE_NAME_X", "quality": q}]}


def rec(score=0.5, level=2, error=False):
    return {"key": "FAKE_KEY_X", "domain": "math", "score": score,
            "level": level, "error": error}


def test_biezacy_scorer_poprawne_dane_i_bez_mutacji():
    d=doc([rec(.1,1), rec(.4,2), rec(1,6)])
    before=deepcopy(d); result=audit_quality_summary(d)
    assert d==before and result['status']=='ograniczony'
    assert result['liczniki']['rozne_pct']==0
    assert result['liczniki']['rozne_score']==0
    assert result['liczniki']['rozne_max']==0
    assert 'FAKE_NAME_X' not in json.dumps(result) and 'FAKE_KEY_X' not in json.dumps(result)


@pytest.mark.parametrize('field,delta', [('score',0.001),('max',0.001),('pct',0.01)])
def test_wykrywa_zmiane_pola(field,delta):
    d=doc([rec(.5,2)]); d['models'][0]['quality'][field]+=delta
    result=audit_quality_summary(d)
    assert result['status']=='sygnaly' and result['liczniki']['rozne_'+field]==1


def test_iloraz_zaokraglonych_sum_nie_jest_podstawa():
    d=doc([rec(.01,2)])
    q=d['models'][0]['quality']
    assert q['pct']==1.0
    assert round(100*q['score']/q['max'],2)!=q['pct']
    assert audit_quality_summary(d)['status']=='ograniczony'


@pytest.mark.parametrize('rows', [[], [rec(error=True)]])
def test_brak_ocen_to_niepelne_dane(rows):
    result=audit_quality_summary(doc(rows))
    assert result['status']=='niepelne_dane'
    assert result['liczniki']['modele_bez_aktywnych']==1


@pytest.mark.parametrize('field,value', [('pct','40'),('pct',True),('pct',float('nan')),
                                        ('max',float('inf')),('score',-1),('coverage_pct',101)])
def test_bledna_deklaracja_sygnal(field,value):
    d=doc([rec()]); d['models'][0]['quality'][field]=value
    result=audit_quality_summary(d)
    assert result['status']=='sygnaly' and result['liczniki']['bledne_deklaracje']>=1


@pytest.mark.parametrize('field,value', [('level',1.0),('level','2'),('score','0.5'),
                                        ('score',True),('score',float('nan')),('error','false')])
def test_nieporownywalny_rekord_nie_jest_zerem(field,value):
    d=doc([rec()]); d['models'][0]['quality']['tasks'][0][field]=value
    result=audit_quality_summary(d)
    assert result['niepelne_dane'] is True
    assert result['status']=='niepelne_dane'
    assert result['liczniki']['nieporownane_modele']==1
    assert result['liczniki']['rozne_pct']==0


def test_ostrzezenie_ma_pierwszenstwo_przy_rowoczesnej_niepelnosci():
    d=doc([rec()]);q=d['models'][0]['quality'];q.pop('coverage_pct');q['pct']=101
    result=audit_quality_summary(d)
    assert result['niepelne_dane'] and result['status']=='sygnaly'
    assert result['liczniki']['brak_deklaracji']==1
    assert result['liczniki']['bledne_deklaracje']==1


def test_status_ograniczony_nie_jest_audytem_kluczy():
    rows=[rec(.4,2), rec(.4,2)]  # świadomie powtórzony klucz
    result=audit_quality_summary(doc(rows))
    assert result['status']=='ograniczony'
    assert 'kluczy' in result['uwaga']


def test_blede_rekordy_nie_powoduja_porownania_czesciowej_sumy():
    d=doc([rec(0.2, 1), rec(0.8, 2)])
    d['models'][0]['quality']['tasks'].append('FAKE_PRIVATE_BAD_RECORD')
    result=audit_quality_summary(d)
    assert result['status']=='niepelne_dane'
    assert result['liczniki']['rekordy_nieobiektowe']==1
    assert result['liczniki']['nieporownane_modele']==1
    assert all(result['liczniki']['rozne_'+x]==0 for x in ('score','max','pct'))
    assert 'FAKE_PRIVATE_BAD_RECORD' not in json.dumps(result)


def test_scorer_wyklucza_error_i_pozwala_na_brak_flagi():
    rows=[rec(0.4, 2), rec(1.0, 6, True)]
    rows[0].pop('error')
    assert audit_quality_summary(doc(rows))['status']=='ograniczony'


def test_score_wieksze_od_max_sygnal_nawet_gdy_tasks_niedostepne():
    d={'models':[{'quality':{'score':2,'max':1,'pct':50,'coverage_pct':50}}]}
    result=audit_quality_summary(d)
    assert result['status']=='sygnaly' and result['niepelne_dane']
    assert result['liczniki']['score_wieksze_od_max']==1


def test_limity_laczne_oddzielnie_dla_modeli_i_rekordow():
    with pytest.raises(ValueError, match='limit modeli'):
        audit_quality_summary({'models':[None]*129})
    d={'models':[{'quality':{'tasks':[{}]*50001}}]}
    with pytest.raises(ValueError, match='limit rekordow'):
        audit_quality_summary(d)


def test_puste_modele_i_brak_tasks_to_niepelne_dane():
    for d in ({}, {'models':[]}, {'models':[{'quality':{}}]}):
        assert audit_quality_summary(d)['status']=='niepelne_dane'


def test_cli_kody_i_brak_odbijania_markerow(tmp_path):
    d=doc([rec()]);path=tmp_path/'FAKE_PRIVATE_PATH_X.json'
    for mode,expected in [('good',0),('warning',1),('missing',2)]:
        variant=deepcopy(d);q=variant['models'][0]['quality']
        if mode=='warning':q['pct']=101
        if mode=='missing':q.pop('max')
        path.write_text(json.dumps(variant),encoding='utf8')
        proc=subprocess.run([sys.executable,'tools/audyt_podsumowania_jakosci.py',str(path)],capture_output=True,text=True)
        assert proc.returncode==expected
        assert 'FAKE_' not in proc.stdout+proc.stderr
        json.loads(proc.stdout,parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))


def test_cli_odrzuca_niestandardowy_nan_w_calym_dokumencie(tmp_path):
    d=doc([rec()]);d['models'][0]['quality']['pct']=float('nan')
    path=tmp_path/'input.json';path.write_text(json.dumps(d),encoding='utf8')
    proc=subprocess.run([sys.executable,'tools/audyt_podsumowania_jakosci.py',str(path)],capture_output=True,text=True)
    assert proc.returncode==2 and json.loads(proc.stdout)['status']=='nieznany'


def test_cli_nie_odzwierciedla_sciezki_i_blednego_klucza(tmp_path):
    path=tmp_path/'FAKE_PRIVATE_PATH_X.json';path.write_text('{"FAKE_PRIVATE_KEY_X":1,"FAKE_PRIVATE_KEY_X":2}',encoding='utf8')
    proc=subprocess.run([sys.executable,'tools/audyt_podsumowania_jakosci.py',str(path)],capture_output=True,text=True)
    assert proc.returncode==2
    assert 'FAKE_PRIVATE' not in proc.stdout+proc.stderr
    assert json.loads(proc.stdout)['status']=='nieznany'
