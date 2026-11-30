"""B145: audyt deklaracji liczności/średniej, bez interpretowania treści."""
import copy,json,subprocess,sys
from pathlib import Path
import pytest
from localbench.v3.self_grade_summary_audit import audit_self_grade_summary
from localbench.scoring import summarize


def row(key='fake-key',**kw):return {'key':key,'domain':'fake','level':1,'score':0,**kw}
def make(rows):return {'models':[{'name':'secret-model','quality':summarize(rows)}]}

def test_prawidlowe_podsumowanie_i_pusty_plan():
 for rows in ([],[row(self_grade_pct='42.5'),row(self_grade_pct=50,error=True),row(self_grade_pct=True)]):
  d=make(rows);before=copy.deepcopy(d);r=audit_self_grade_summary(d)
  assert r['status']=='brak_wykrytych_ostrzezen' and not r['niepelne_dane']
  assert d==before and 'secret-model' not in json.dumps(r)


def test_rozne_deklaracje_i_blad_samooceny():
 d=make([row(self_grade_pct=100,self_grade_error='secret-error')]);q=d['models'][0]['quality']
 q['self_grade_numeric_count']=2;q['self_grade_pct']=0
 r=audit_self_grade_summary(d);s=r['sygnaly']
 assert r['status']=='ostrzezenia' and not r['niepelne_dane']
 assert s['rozne_liczniki']==s['rozne_srednie']==s['numeryczne_z_bledem_samooceny']==1
 assert 'secret-error' not in json.dumps(r)


def test_stary_wynik_brak_licznika_nie_jest_zerem():
 d=make([row(self_grade_pct=25)]);del d['models'][0]['quality']['self_grade_numeric_count']
 r=audit_self_grade_summary(d);assert r['status']=='niepelne_dane' and r['niepelne_dane']
 assert r['sygnaly']['brak_licznika']==1 and r['sygnaly']['rozne_liczniki']==0

@pytest.mark.parametrize('field,value',[('self_grade_numeric_count',True),('self_grade_numeric_count','1'),
 ('self_grade_numeric_count',-1),('self_grade_numeric_count',None),('self_grade_pct',True),
 ('self_grade_pct','25'),('self_grade_pct',101),('self_grade_pct',float('nan'))])
def test_zly_typ_deklaracji_to_niewiedza(field,value):
 d=make([row(self_grade_pct=25)]);d['models'][0]['quality'][field]=value
 r=audit_self_grade_summary(d);assert r['status']=='niepelne_dane' and r['niepelne_dane']


def test_obie_sytuacje_raportowane_jednoczesnie():
 d=make([row(self_grade_pct=30)]);d['models'][0]['quality']['self_grade_numeric_count']=0
 d['models'].append({'quality':{'tasks':[None]}})
 r=audit_self_grade_summary(d)
 assert r['status']=='ostrzezenia' and r['niepelne_dane']
 assert r['sygnaly']['rozne_liczniki']==1 and r['sygnaly']['rekordy_nieobiektowe']==1

@pytest.mark.parametrize('d',[None,{}, {'models':[]},{'models':[None]},{'models':[{'quality':{}}]}])
def test_brak_modelu_lub_taskow_nie_daje_zielonego_statusu(d):
 assert audit_self_grade_summary(d)['status']=='niepelne_dane'


def test_zbyt_wiele_modeli_i_taskow():
 with pytest.raises(ValueError):audit_self_grade_summary({'models':[None]*129})
 with pytest.raises(ValueError):audit_self_grade_summary({'models':[{'quality':{'tasks':[None]*50001}}]})


def test_cli_statusy_i_nie_wypisuje_danych(tmp_path):
 script=Path(__file__).resolve().parents[1]/'tools/audyt_samooceny.py';f=tmp_path/'secret-path.json'
 d=make([row(self_grade_pct=20)])
 def run(data):
  f.write_text(data,encoding='utf-8');return subprocess.run([sys.executable,str(script),str(f)],text=True,capture_output=True)
 a=run(json.dumps(d));assert a.returncode==0
 d['models'][0]['quality']['self_grade_numeric_count']=2
 b=run(json.dumps(d));assert b.returncode==1
 c=run('{"models":[],"models":[]}');assert c.returncode==2
 d['models'][0]['quality'].pop('self_grade_numeric_count')
 e=run(json.dumps(d));assert e.returncode==2
 for r in (a,b,c,e):
  assert 'secret-' not in r.stdout+r.stderr
  json.loads(r.stdout)
