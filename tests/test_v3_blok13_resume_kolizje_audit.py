"""Opt-in diagnostyka, fikcyjne dane; brak evaluatorów i modeli."""
import copy,json,subprocess,sys
from pathlib import Path
import pytest
from localbench.v3.resume_collision_audit import audit_resume_collisions


def doc(rows,name='model'):
    return {'models':[{'name':name,'quality':{'tasks':rows}}]}


def test_kolejnosc_i_rodzaje_kolizji():
    b=doc([{'key':'a','error':True},{'key':'b','score':.2},{'key':'c','error':True}])
    p=doc([{'key':'a'},{'key':'b','score':.8},{'key':'c','error':True},{'key':'d','score':.9}])
    q=doc([{'key':'a','score':1},{'key':'b','error':True},{'key':'c','score':'0.7'}])
    original=copy.deepcopy([b,p,q]);r=audit_resume_collisions([b,p,q]);assert [b,p,q]==original
    assert r['status']=='ograniczony'
    n=r['liczniki']
    assert n['baza_rekordy']==3 and n['latki_rekordy']==7
    assert n['nowy_klucz']==1 and n['kolizje']==6
    assert n['zastapiono_blad']==2 and n['utrzymano_bez_bledu_wobec_bez_bledu']==2
    assert n['utrzymano_bez_bledu_wobec_bledu']==1 and n['utrzymano_blad_wobec_bledu']==1
    assert n['zastapiono_blad_brak_score']==1 and n['zastapiono_blad_niepoprawny_score']==1
    assert n['wynik_brak_score_bez_bledu']==1 and n['wynik_niepoprawny_score_bez_bledu']==1
    assert n['wynik_brak_flagi_error']==4 and n['wynik_rekordy']==4


def test_odwrocona_kolejnosc_zmienia_wybor():
    b=doc([{'key':'a','error':True}]);p=doc([{'key':'a'}]);q=doc([{'key':'a','score':1}])
    assert audit_resume_collisions([b,p,q])['liczniki']['wynik_brak_score_bez_bledu']==1
    assert audit_resume_collisions([b,q,p])['liczniki']['wynik_brak_score_bez_bledu']==0


@pytest.mark.parametrize('documents',[
 [],[doc([])], [doc([]),doc([],name='other')],
 [doc([]),{'tasks':[]}],
 [doc([{'key':'a'},{'key':'a'}]),doc([])],
 [doc([]),doc([{'key':'a','error':'false'}])],
 [doc([]),doc([{'key':[]}])],
 [doc([]),doc([42])],
 [doc([]),doc([],name=['x'])],
 [doc([]),doc([])]*5,
])
def test_nieobslugiwane_bez_czesciowych_licznikow(documents):
    r=audit_resume_collisions(documents)
    assert r['status']=='niepelne_dane' and 'liczniki' not in r


def test_score_typy():
    vals=[None,True,'0.5',-1,2,[],{},float('nan'),float('inf'),10**400]
    b=doc([{'key':str(i),'score':v} for i,v in enumerate(vals)] + [{'key':'missing'}, {'key':'valid','score':.5}])
    r=audit_resume_collisions([b,doc([])]);assert r['liczniki']['wynik_niepoprawny_score_bez_bledu']==10
    assert r['liczniki']['wynik_brak_score_bez_bledu']==1


def test_cli_bez_tresci_i_duplicate_json(tmp_path):
    root=Path(__file__).resolve().parents[1];tool=root/'tools/audyt_kolizji_resume.py'
    a=tmp_path/'a.json';p=tmp_path/'p.json';a.write_text(json.dumps(doc([{'key':'FAKE_MARKER','error':True}])))
    p.write_text(json.dumps(doc([{'key':'FAKE_MARKER'}])))
    r=subprocess.run([sys.executable,str(tool),str(a),str(p)],text=True,capture_output=True,cwd=root)
    assert r.returncode==0 and 'FAKE_MARKER' not in r.stdout+r.stderr
    assert json.loads(r.stdout)['liczniki']['wynik_brak_score_bez_bledu']==1
    p.write_text('{"models":[],"models":[]}')
    r=subprocess.run([sys.executable,str(tool),str(a),str(p)],text=True,capture_output=True,cwd=root)
    assert r.returncode==2 and json.loads(r.stdout)['status']=='niepelne_dane'


@pytest.mark.parametrize('bad',[b'{"x":NaN}',b'{"x":1e999}',b'\xff',b'['*2000])
def test_cli_odrzuca_niepoprawny_json_bez_echa(tmp_path,bad):
    root=Path(__file__).resolve().parents[1];tool=root/'tools/audyt_kolizji_resume.py'
    a=tmp_path/'a.json';p=tmp_path/'p.json';a.write_text(json.dumps(doc([])));p.write_bytes(bad)
    r=subprocess.run([sys.executable,str(tool),str(a),str(p)],text=True,capture_output=True,cwd=root)
    assert r.returncode==2 and json.loads(r.stdout)['powod']=='niepoprawny_plik_lub_limit'
    assert 'Traceback' not in r.stderr


def test_limity_w_bibliotece():
    b=doc([{'key':str(i),'score':0} for i in range(50_000)])
    assert audit_resume_collisions([b,doc([])])['status']=='ograniczony'
    r=audit_resume_collisions([b,doc([{'key':'x'}])])
    assert r['status']=='niepelne_dane' and r['powod']=='limit_rekordow' and 'liczniki' not in r


def test_zadnego_modelu_nie_traktuje_jako_sukcesu():
    assert audit_resume_collisions([{'models':[]},doc([])])['status']=='niepelne_dane'


def test_cli_limit_calkowity_i_liczba_plikow(tmp_path):
    root=Path(__file__).resolve().parents[1];tool=root/'tools/audyt_kolizji_resume.py'
    a=tmp_path/'a.json';p=tmp_path/'p.json';a.write_text(json.dumps(doc([])))
    p.write_bytes(b' '*(20*1024*1024))
    run=lambda *paths:subprocess.run([sys.executable,str(tool),*map(str,paths)],text=True,capture_output=True,cwd=root)
    r=run(a,p);assert r.returncode==2 and json.loads(r.stdout)['powod']=='niepoprawny_plik_lub_limit'
    r=run(a);assert r.returncode==2 and json.loads(r.stdout)['powod']=='liczba_plikow'
    r=run(*([a]*10));assert r.returncode==2 and json.loads(r.stdout)['powod']=='liczba_plikow'


def test_status_zero_nie_potwierdza_zgodnosci_runspec():
    b=doc([{'key':'a','error':True}]);p=doc([{'key':'a','score':1}])
    b['models'][0]['quality']['run_spec_id']='fake-run-a'
    p['models'][0]['quality']['run_spec_id']='fake-run-b'
    assert audit_resume_collisions([b,p])['status']=='ograniczony'
    assert 'RunSpec' in audit_resume_collisions([b,p])['uwaga']
