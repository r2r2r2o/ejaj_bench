"""Deklaracje grupowe: fikcyjne dane, bez modeli i evaluatorów."""
from copy import deepcopy
import json
import math
import subprocess
import sys

import pytest
from localbench.scoring import summarize
from localbench.v3.quality_groups_audit import audit_quality_groups


def rec(score=.5, level=2, domain='PRIVATE_DOMAIN', error=False):
    return {'key':'PRIVATE_KEY','domain':domain,'level':level,'score':score,'error':error}


def doc(rows):
    return {'models':[{'name':'PRIVATE_MODEL','quality':summarize(rows)}]}


def test_zgodnosc_z_biezacym_scorerem_bez_mutacji_i_ujawnienia():
    d=doc([rec(.1,1),rec(.4,2),rec(1,6,'other'),rec(error=True)])
    old=deepcopy(d); r=audit_quality_groups(d)
    assert d==old and r['status']=='ograniczony' and not r['niepelne_dane']
    assert r['liczniki']['rozne_pola']==0 and 'PRIVATE_' not in json.dumps(r)


@pytest.mark.parametrize('map_name,key,field,delta',[
 ('by_domain','PRIVATE_DOMAIN','score',.01),('by_domain','PRIVATE_DOMAIN','max',.01),
 ('by_domain','PRIVATE_DOMAIN','pct',.01),('by_domain','PRIVATE_DOMAIN','count',1),
 ('by_level','2','score',.01),('by_level','2','max',.01),
 ('by_level','2','pct',.01),('by_level','2','count',1)])
def test_wykrywa_zmienione_pola(map_name,key,field,delta):
    d=doc([rec()]); d['models'][0]['quality'][map_name][key][field]+=delta
    r=audit_quality_groups(d)
    assert r['status']=='sygnaly' and r['liczniki']['rozne_pola']==1


def test_zaokraglenie_grupowego_score_i_max_jest_niezgodnoscia():
    d=doc([rec(.5,2)]); q=d['models'][0]['quality']
    q['by_level']['2']['max']=round(q['by_level']['2']['max'],3)
    assert audit_quality_groups(d)['status']=='sygnaly'


def test_brak_i_nadmiar_grup_a_brak_pola():
    d=doc([rec()]);q=d['models'][0]['quality']; del q['by_domain']['PRIVATE_DOMAIN'];q['by_level']['FAKE_EXTRA']={};del q['by_level']['2']['pct']
    r=audit_quality_groups(d)
    assert r['status']=='sygnaly' and r['niepelne_dane']
    assert r['liczniki']['brak_grupy']==1 and r['liczniki']['nadmiar_grupy']==1 and r['liczniki']['brak_pola']==1
    assert 'FAKE_EXTRA' not in json.dumps(r)


@pytest.mark.parametrize('field,value', [('count',True),('count',-1),('score','1'),('score',float('inf')),('max',-1),('pct',101),('pct',float('nan'))])
def test_bledna_deklaracja_sygnal(field,value):
    d=doc([rec()]);d['models'][0]['quality']['by_level']['2'][field]=value
    r=audit_quality_groups(d); assert r['status']=='sygnaly' and r['liczniki']['bledne_pola']==1


@pytest.mark.parametrize('field,value', [('level',1.0),('level','2'),('score','0.5'),('score',True),('score',float('nan')),('error','false'),('domain',''),('domain',None)])
def test_niewspierane_rekordy_nie_powoduja_porownania_czesciowej_listy(field,value):
    d=doc([rec(),rec(.7,1)]);q=d['models'][0]['quality'];q['tasks'][0][field]=value
    q['by_level']['2']['score']=999
    r=audit_quality_groups(d)
    assert r['status']=='niepelne_dane' and r['niepelne_dane']
    assert r['liczniki']['nieporownane_modele']==1 and r['liczniki']['rozne_pola']==0


@pytest.mark.parametrize('rows',[[],[rec(error=True)]])
def test_puste_lub_same_bledy_niepelne(rows):
    r=audit_quality_groups(doc(rows));assert r['status']=='niepelne_dane' and r['liczniki']['bez_aktywnych']==1


def test_bledy_pomijane_i_brak_error_jak_w_scorerze():
    rows=[rec(.2,1),rec(1,6,error=True)];rows[0].pop('error')
    assert audit_quality_groups(doc(rows))['status']=='ograniczony'


def test_brak_mapy_i_nieobiektowe():
    d=doc([rec()]);d['models'][0]['quality']['by_domain']=None
    d['models'][0]['quality']['by_level']['2']='PRIVATE_BAD'
    r=audit_quality_groups(d); assert r['status']=='niepelne_dane' and r['liczniki']['bledna_mapa']==1 and r['liczniki']['bledna_grupa']==1
    assert 'PRIVATE_BAD' not in json.dumps(r)


def test_sygnaly_maja_pierwszenstwo_przy_niepelnosci_innego_modelu():
    d=doc([rec()]); d['models'][0]['quality']['by_level']['2']['pct']=101
    d['models'].append({'quality':{'tasks':[]}})
    r=audit_quality_groups(d)
    assert r['status']=='sygnaly' and r['niepelne_dane'] and r['liczniki']['brak_mapy']==2


def test_all_error_z_nadmiarowa_grupa_sygnal_i_niepelnosc():
    d=doc([rec(error=True)]);d['models'][0]['quality']['by_level']['6']={}
    r=audit_quality_groups(d)
    assert r['status']=='sygnaly' and r['niepelne_dane'] and r['liczniki']['nadmiar_grupy']==1


def test_nie_jest_audytem_kluczy_ani_innych_pol():
    d=doc([rec(),rec()]);q=d['models'][0]['quality'];q['by_domain']['PRIVATE_DOMAIN']['other']='PRIVATE_TEXT'
    r=audit_quality_groups(d)
    assert r['status']=='ograniczony' and 'kluczy' in r['uwaga'] and 'PRIVATE_TEXT' not in json.dumps(r)


def test_error_true_pomija_reszte_rekordu():
    d=doc([rec()]); d['models'][0]['quality']['tasks'].append({'error':True,'score':'PRIVATE_DATA'})
    assert audit_quality_groups(d)['status']=='ograniczony'


def test_limit_modeli_rekordow_i_grup():
    with pytest.raises(ValueError):audit_quality_groups({'models':[None]*129})
    with pytest.raises(ValueError):audit_quality_groups({'models':[{'quality':{'tasks':[{}]*50001}}]})
    d=doc([rec()]);d['models'][0]['quality']['by_domain']={str(n):{} for n in range(50001)}
    with pytest.raises(ValueError):audit_quality_groups(d)


def test_cli_syg_niepelne_i_poufne_sciezki(tmp_path):
    d=doc([rec()]); p=tmp_path/'PRIVATE_PATH.json'
    for mode,rc in [('ok',0),('syg',1),('missing',2)]:
        variant=deepcopy(d);q=variant['models'][0]['quality']
        if mode=='syg':q['by_level']['2']['pct']=101
        if mode=='missing':del q['by_domain']
        p.write_text(json.dumps(variant),encoding='utf8')
        r=subprocess.run([sys.executable,'tools/audyt_grup_jakosci.py',str(p)],capture_output=True,text=True)
        assert r.returncode==rc and 'PRIVATE_' not in r.stdout+r.stderr
        json.loads(r.stdout,parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
    p.write_text('{"PRIVATE_MARK":1,"PRIVATE_MARK":2}',encoding='utf8')
    r=subprocess.run([sys.executable,'tools/audyt_grup_jakosci.py',str(p)],capture_output=True,text=True)
    assert r.returncode==2 and 'PRIVATE_' not in r.stdout+r.stderr and json.loads(r.stdout)['status']=='nieznany'
