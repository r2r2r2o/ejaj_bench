"""B154: diagnostyka fikcyjnych checkpointów, bez wartości wejściowych na wyjściu."""
import copy,json,subprocess,sys
from pathlib import Path
import pytest
from localbench.v3.checkpoint_audit import audit_checkpoint

ROOT=Path(__file__).resolve().parents[1]


def checkpoint():
 return {'format':1,'model':'fake-secret-model','total':3,'zapisano':2,
         'planned_keys':['fake-a','fake-b','fake-c'],
         'states':{'fake-a':'scored','fake-b':'error','fake-c':'pending'},
         'tasks':[{'key':'fake-a','score':1,'error':False,'detail':'sensitive-detail'},
                  {'key':'fake-b','score':0,'error':True,'detail':'fake error'}]}


def test_ograniczony_nie_znaczy_pelny():
 d=checkpoint();before=copy.deepcopy(d);r=audit_checkpoint(d)
 assert d==before and r['status']=='ograniczony'
 assert r['planowane']==3 and r['rekordy']==2 and r['bez_bledu']==1
 assert r['bez_rekordu']==1 and r['proporcja_bez_bledu_do_planu_pct']==33.33
 assert not r['sygnaly'] and not r['brak_danych']
 assert 'fake-' not in json.dumps(r) and 'sensitive-detail' not in json.dumps(r)


@pytest.mark.parametrize('mutation,code',[
 (lambda d:d.update(total=4),'total_vs_plan'),
 (lambda d:d.update(zapisano=1),'zapisano_vs_rekordy'),
 (lambda d:d['planned_keys'].append('fake-a'),'duplikaty_planu'),
 (lambda d:d['tasks'].append(dict(d['tasks'][0])),'duplikaty_rekordow'),
 (lambda d:d['tasks'][0].update(key='sensitive-extra'),'rekordy_poza_planem'),
 (lambda d:d['states'].update({'fake-a':'error'}),'stan_vs_rekord'),
 (lambda d:d['states'].update({'fake-c':'scored'}),'stan_koncowy_bez_rekordu'),
])
def test_sygnaly_nie_podaja_kluczy(mutation,code):
 d=checkpoint();mutation(d);r=audit_checkpoint(d)
 assert r['status']=='sygnaly' and code in r['sygnaly']
 assert all(s not in json.dumps(r) for s in ['fake-a','fake-b','sensitive-extra','sensitive-detail'])


@pytest.mark.parametrize('mutation',[
 lambda d:d.pop('total'),lambda d:d.update(total=True),lambda d:d.update(total=-1),
 lambda d:d.pop('zapisano'),lambda d:d.update(zapisano=False),
 lambda d:d.pop('planned_keys'),lambda d:d.update(planned_keys=['fake-a',None]),
 lambda d:d.pop('tasks'),lambda d:d['tasks'][0].update(error=None),
 lambda d:d['tasks'][0].update(error=0),lambda d:d.pop('states'),
 lambda d:d['states'].pop('fake-a'),lambda d:d['states'].update({'fake-a':'wrong'}),
 lambda d:d['tasks'][0].update(detail={'secret':'x'}),
])
def test_braki_nie_sa_falszem(mutation):
 d=checkpoint();mutation(d);r=audit_checkpoint(d)
 assert r['status'] in ('niepelne_dane','sygnaly') and r['brak_danych']


def test_prymat_sygnalow_i_brakow():
 d=checkpoint();d['total']=4;d.pop('states');r=audit_checkpoint(d)
 assert r['status']=='sygnaly' and 'total_vs_plan' in r['sygnaly'] and r['brak_danych']


def test_pusty_plan_nie_jest_dzieleniem_przez_zero():
 d={'total':0,'zapisano':0,'planned_keys':[],'states':{},'tasks':[]}
 r=audit_checkpoint(d)
 assert r['status']=='ograniczony' and r['proporcja_bez_bledu_do_planu_pct'] is None


def test_checkpoint_z_realnego_writera_na_fikcyjnych_danych(tmp_path):
 from types import SimpleNamespace
 from localbench.result_store import zapisz_checkpoint
 d=checkpoint();d['tasks'][0].pop('error');p=tmp_path/'checkpoint.json'
 spec=SimpleNamespace(spec_id='fake',planned_keys=d['planned_keys'])
 assert zapisz_checkpoint(str(p),d['tasks'],d['total'],d['model'],1,0,'',spec=spec,states=d['states'])
 r=audit_checkpoint(json.loads(p.read_text()))
 assert r['status']=='ograniczony' and r['bez_rekordu']==1 and r['proporcja_bez_bledu_do_planu_pct']==33.33
 assert r['brak_flagi_bledu']==1 and r['bez_bledu']==1


def test_cli_limity_i_prywatnosc(tmp_path):
 script=ROOT/'tools/audyt_checkpoint.py';path=tmp_path/'sensitive-name.json'
 def run(content):
  path.write_bytes(content);p=subprocess.run([sys.executable,str(script),str(path)],capture_output=True,text=True,timeout=15)
  assert str(path) not in p.stdout and 'sensitive-name' not in p.stdout and p.stderr==''
  return p.returncode,json.loads(p.stdout)
 rc,r=run(json.dumps(checkpoint()).encode());assert rc==0 and r['status']=='ograniczony'
 assert all(x not in json.dumps(r) for x in ['fake-a','fake-secret-model','sensitive-detail'])
 rc,r=run(b'{"x":1,"x":2}');assert rc==2 and r['status']=='nieznany'
 rc,r=run(b'{"x":NaN}');assert rc==2 and r['status']=='nieznany'
 rc,r=run(b'{"x":1e999}');assert rc==2 and r['status']=='nieznany'
 rc,r=run(b'\xff');assert rc==2 and r['status']=='nieznany'
 rc,r=run(b' '* (20*1024*1024+1));assert rc==2 and r['status']=='nieznany'
