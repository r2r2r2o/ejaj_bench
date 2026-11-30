"""B158: tylko fikcyjne podsumowania; audyt bez wpływu na score."""
import copy,json,subprocess,sys
from pathlib import Path
import pytest
from localbench.scoring import summarize
from localbench.v3.self_grade_levels_audit import audit_self_grade_levels
ROOT=Path(__file__).resolve().parents[1]


def doc():
 rows=[{'key':'private-a','domain':'wiedza','level':1,'score':1.,'self_grade_pct':100.},
       {'key':'private-b','domain':'wiedza','level':6,'score':.2,'self_grade_pct':0.},
       {'key':'private-c','domain':'wiedza','level':1,'score':.5}]
 return {'models':[{'name':'private-model','quality':summarize(rows)}]}


def test_prawidlowe_brak_danych_poufnych_i_mutacji():
 d=doc();old=copy.deepcopy(d);r=audit_self_grade_levels(d)
 assert r['status']=='ograniczony' and d==old
 assert all(x not in json.dumps(r) for x in ('private-a','private-b','private-c','private-model'))
 assert 'nie dowodzi' in r['uwaga'].lower()

@pytest.mark.parametrize('group,field',[
 ('self_grade_by_level','count'),('self_grade_by_level','numeric_count'),
 ('self_grade_by_level','pct'),('self_grade_by_level','mean_pct'),
 ('by_level','self_grade_count'),('by_level','self_grade_pct'),('by_level','self_grade_mean_pct'),
])
def test_wykrywa_kazde_z_siedmiu_pol(group,field):
 d=doc();d['models'][0]['quality'][group]['1'][field]=0
 r=audit_self_grade_levels(d)
 assert r['status']=='sygnaly' and r['liczniki']['rozne_pola']==1

@pytest.mark.parametrize('level',[None,True,False,0,7,-1,1.9,'1','nan',{},[]])
def test_niepoprawny_poziom_to_brak_danych(level):
 d=doc();d['models'][0]['quality']['tasks'][0]['level']=level
 r=audit_self_grade_levels(d)
 assert r['status']=='niepelne_dane' and r['liczniki']['modele_niepoprawne_poziomy']==1


def test_pominiety_error_nie_wymaga_poziomu():
 d=doc();d['models'][0]['quality']['tasks'].append({'key':'private-x','level':None,'error':True})
 assert audit_self_grade_levels(d)['status']=='ograniczony'

@pytest.mark.parametrize('group',['self_grade_by_level','by_level'])
def test_brak_lub_dodatkowy_poziom_jest_sygnalem(group):
 d=doc();q=d['models'][0]['quality'];q[group].pop('1');q[group]['3']={}
 r=audit_self_grade_levels(d)
 assert r['status']=='sygnaly' and r['liczniki']['brak_grupy']==1 and r['liczniki']['nadmiar_grupy']==1


def test_stare_brak_pola_lub_zly_typ_to_niepelne():
 d=doc();q=d['models'][0]['quality'];q['self_grade_by_level']['1'].pop('numeric_count')
 q['by_level']['1']['self_grade_mean_pct']=True
 r=audit_self_grade_levels(d)
 assert r['status']=='niepelne_dane'
 assert r['liczniki']['brak_pola']==1 and r['liczniki']['bledny_typ_pola']==1


def test_sygnal_nad_niekompletnoscia():
 d=doc();q=d['models'][0]['quality'];q['self_grade_by_level']['1']['pct']=0
 q['self_grade_by_level']['1'].pop('numeric_count')
 r=audit_self_grade_levels(d)
 assert r['status']=='sygnaly' and r['niepelne_dane'] is True


def test_cli_dane_i_niepoprawny_json(tmp_path):
 p=tmp_path/'private-file.json';tool=ROOT/'tools/audyt_samooceny_poziomow.py'
 def run(payload):
  p.write_bytes(payload);proc=subprocess.run([sys.executable,str(tool),str(p)],capture_output=True,text=True,timeout=20)
  assert not proc.stderr and all(x not in proc.stdout for x in ('private-file','private-a','private-model'))
  return proc.returncode,json.loads(proc.stdout)
 code,r=run(json.dumps(doc()).encode());assert code==0 and r['status']=='ograniczony'
 code,r=run(b'{"a":1,"a":2}');assert code==2 and r['status']=='niepelne_dane'
 code,r=run(b'{"a":NaN}');assert code==2 and r['status']=='niepelne_dane'
 code,r=run(b'{"a":1e999}');assert code==2 and r['status']=='niepelne_dane'


def test_twarde_limity_liczby_modeli_i_rekordow():
 with pytest.raises(ValueError):audit_self_grade_levels({'models':[{}]*129})
 with pytest.raises(ValueError):audit_self_grade_levels({'models':[{'quality':{'tasks':[{}]*50001}}]})


@pytest.mark.parametrize('bad',[float('nan'),float('inf'),-0.1,100.1,'50',True])
def test_niepoprawny_procent_to_niepelne(bad):
 d=doc();d['models'][0]['quality']['self_grade_by_level']['1']['pct']=bad
 r=audit_self_grade_levels(d)
 assert r['status']=='niepelne_dane' and r['liczniki']['bledny_typ_pola']==1
