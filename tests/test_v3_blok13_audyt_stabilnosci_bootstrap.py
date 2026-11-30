"""B157: fikcyjne wyniki, audyt tylko opisowy i ograniczony zasobowo."""
import copy,json,subprocess,sys
from pathlib import Path
import pytest
from localbench.v3.bootstrap_stability_audit import audit_bootstrap_stability
from localbench.v3 import reporter

ROOT=Path(__file__).resolve().parents[1]

def doc(n=5):
 return {'models':[{'name':m,'quality':{'tasks':[{'key':f'sensitive-key-{i}',
  'level':1,'score':(.6 if i%2 else .8) if m=='private-a' else .2} for i in range(n)]}}
  for m in ('private-a','private-b')]}

def test_wynik_jest_agregatem_nie_zmienia_wejscia():
 d=doc();orig=copy.deepcopy(d)
 r=audit_bootstrap_stability(d,'private-a','private-b',n_seeds=3,reps=100)
 assert d==orig and r['status']=='ograniczony' and r['pary']==5
 assert r['seedy']==3 and r['repliki_bootstrap']==100
 assert r['dopuszczone']+r['niedopuszczone']==3
 assert not any(x in json.dumps(r) for x in ('private-a','private-b','sensitive-key'))
 assert 'nie gwarantuje' in r['uwaga'].lower()

@pytest.mark.parametrize('kw',[
 {'n_seeds':True},{'n_seeds':1},{'n_seeds':21},{'n_seeds':2.0},
 {'reps':True},{'reps':99},{'reps':4001},{'reps':100.0},
 {'n_seeds':20,'reps':4000},
])
def test_limity_odmowa(kw):
 d=doc(30);r=audit_bootstrap_stability(d,'private-a','private-b',**kw)
 assert r['status']=='niepelne_dane' and r['powod'] in ('niepoprawny_budzet','przekroczony_budzet')

@pytest.mark.parametrize('docmod,pair',[
 (lambda d:None,('private-a','private-a')),
 (lambda d:None,('private-a','brak')),
 (lambda d:d['models'].append(copy.deepcopy(d['models'][0])),('private-a','private-b')),
 (lambda d:d.update(models='bad'),('private-a','private-b')),
 (lambda d:d['models'][0]['quality'].update(tasks=None),('private-a','private-b')),
])
def test_niemozliwa_para_nie_ujawnia_wejscia(docmod,pair):
 d=doc();docmod(d);r=audit_bootstrap_stability(d,*pair,n_seeds=2,reps=100)
 assert r['status']=='niepelne_dane' and 'private-' not in json.dumps(r)


def test_jeden_rekord_i_wykluczenia():
 d=doc(3);d['models'][0]['quality']['tasks'][1]['score']=None
 d['models'][1]['quality']['tasks'][2]['level']=2
 r=audit_bootstrap_stability(d,'private-a','private-b',n_seeds=2,reps=100)
 assert r['status']=='niepelne_dane' and r['powod']=='mniej_niz_dwie_pary'


def test_obliczenia_zgodne_z_reporterem():
 d=doc(4);a=d['models'][0]['quality']['tasks'];b=d['models'][1]['quality']['tasks']
 r=audit_bootstrap_stability(d,'private-a','private-b',n_seeds=4,reps=100)
 expected=[reporter._delta_ci(list(zip(a,b)),reps=100,seed=i) for i in range(4)]
 assert r['dopuszczone']==sum(e['publishable'] for e in expected)
 assert r['zakres_dolnych_ci']==[min(e['ci'][0] for e in expected),max(e['ci'][0] for e in expected)]
 assert r['zakres_gornych_ci']==[min(e['ci'][1] for e in expected),max(e['ci'][1] for e in expected)]


def test_cli_poufne_wejscia_i_bledy(tmp_path):
 script=ROOT/'tools/audyt_stabilnosci_bootstrap.py';p=tmp_path/'secret-file.json'
 def run(payload):
  p.write_bytes(payload)
  proc=subprocess.run([sys.executable,str(script),str(p),'private-a','private-b','--seedy','2','--repliki','100'],capture_output=True,text=True,timeout=20)
  assert proc.stderr=='' and all(x not in proc.stdout for x in (str(p),'secret-file','private-a','private-b','sensitive-key'))
  return proc.returncode,json.loads(proc.stdout)
 code,result=run(json.dumps(doc()).encode());assert code==0 and result['status']=='ograniczony'
 code,result=run(b'{"x":1,"x":2}');assert code==2 and result['status']=='niepelne_dane'
 code,result=run(b'{"x":NaN}');assert code==2 and result['status']=='niepelne_dane'
 code,result=run(b'{"x":1e999}');assert code==2 and result['status']=='niepelne_dane'
