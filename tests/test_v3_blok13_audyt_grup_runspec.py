"""B141: deklarowane grupy planu vs obecny rejestr, bez danych wyników."""
import hashlib,json,subprocess,sys
from copy import deepcopy
from pathlib import Path
from types import SimpleNamespace
import pytest
from localbench import runspec
from localbench.config import ModelConfig,Settings
from localbench.tasks import get_task
from tools.audits import runspec_group_audit as audit

CLI=Path(__file__).resolve().parents[1]/'tools'/'audyt_grup_runspec.py'
CORE=('schema_version','app_version','scoring','model','settings','planned_keys','prompts')
def rehash(s):s['spec_id']=hashlib.sha256(json.dumps({k:s[k] for k in CORE},sort_keys=True,ensure_ascii=False,default=str).encode()).hexdigest()

@pytest.fixture
def spec(monkeypatch):
 monkeypatch.setattr(runspec,'_registry_snapshot',lambda:{'task_count':2,'interface_version':'task-spec-v3','content_hash':'a'*64,'rubric_hash':'b'*64,'set_hash':'c'*64,'set_label':'FAKE','grader_version':'FAKE',
 'tasks':{k:{'content':'a'*64,'rubric':'b'*64} for k in ('wiedza-stolice','mat-godzina')}})
 return runspec.build_runspec(model=ModelConfig(name='SEKRET_MODEL'),settings=Settings(),tasks=[get_task('wiedza-stolice'),get_task('mat-godzina')],cs_compile=False,max_tokens_cap=1000,concurrency=1,shuffle=False).as_dict()


def test_zgodne_bez_mutacji_i_bez_danych(spec):
 before=deepcopy(spec);out=audit.audit_runspec_groups(spec)
 assert out['status']=='zgodne_deklaracje' and out['niepelne_dane'] is False
 assert spec==before and 'nie dowodzi' in out['zastrzezenie'].lower()
 txt=json.dumps(out,ensure_ascii=False);assert 'SEKRET' not in txt and all(k not in txt for k in spec['planned_keys'])

@pytest.mark.parametrize('field,value,expected',[
 ('domain','inne','roznice'),('capability_group','kod_python_dane','roznice'),
 ('domain',None,'niepelne_dane'),('domain','','niepelne_dane'),
 ('capability_group',None,'niepelne_dane'),('capability_group','nieznana','niepelne_dane'),
 ('capability_group','przyszla_grupa','niepelne_dane')])
def test_rozne_i_nieznane_deklaracje(spec,field,value,expected):
 spec['prompts'][spec['planned_keys'][0]]['v3'][field]=value;rehash(spec)
 out=audit.audit_runspec_groups(spec);assert out['status']==expected

@pytest.mark.parametrize('lookup',['missing','unknown_domain','error'])
def test_nieznany_biezacy_rejestr(spec,monkeypatch,lookup):
 if lookup=='missing':fn=lambda key:None
 elif lookup=='unknown_domain':fn=lambda key:SimpleNamespace(domain='SEKRET_nieznana')
 else:
  def fn(key):raise KeyError('SEKRET')
 monkeypatch.setattr(audit,'get_task',fn);out=audit.audit_runspec_groups(spec)
 assert out['status']==('roznice' if lookup=='unknown_domain' else 'niepelne_dane')
 assert out['niepelne_dane']
 assert 'SEKRET' not in json.dumps(out)


def test_roznica_grupy_i_domeny_sa_oddzielne(spec,monkeypatch):
 monkeypatch.setattr(audit,'get_task',lambda key:SimpleNamespace(domain='polski'))
 out=audit.audit_runspec_groups(spec)
 assert out['status']=='roznice' and out['liczniki']['inne_domeny']==2 and out['liczniki']['inne_grupy']==2


def test_rozna_domena_ta_sama_grupa(spec,monkeypatch):
 monkeypatch.setattr(audit,'get_task',lambda key:SimpleNamespace(domain='bledy' if key==spec['planned_keys'][0] else 'matematyka'))
 out=audit.audit_runspec_groups(spec)
 assert out['status']=='roznice' and out['liczniki']['inne_domeny']==1 and out['liczniki']['inne_grupy']==0


def test_nieprawidlowy_hash(spec):
 spec['app_version']+='zmieniony';assert audit.audit_runspec_groups(spec)['status']=='nieznany'


def cli(*args):return subprocess.run([sys.executable,str(CLI),*map(str,args)],capture_output=True,text=True,timeout=20)

def test_cli_kody_oraz_bez_odbicia(spec,tmp_path):
 p=tmp_path/'SEKRET_SCIEZKA';p.write_text(json.dumps(spec));r=cli(p)
 assert r.returncode==0 and 'SEKRET' not in r.stdout+r.stderr
 v3=spec['prompts'][spec['planned_keys'][0]]['v3'];v3['domain']='INNA';rehash(spec);p.write_text(json.dumps(spec));r=cli(p)
 assert r.returncode==1 and 'SEKRET' not in r.stdout+r.stderr
 p.write_text('{"x":1,"x":2}');r=cli(p);assert r.returncode==2 and json.loads(r.stdout)['status']=='nieznany'
 r=cli(p,'--SEKRET');assert r.returncode==2 and 'SEKRET' not in r.stdout+r.stderr

@pytest.mark.parametrize('kind',['niefinitywny','constant','utf8','oversize'])
def test_cli_niepoprawne_pliki(tmp_path,kind):
 p=tmp_path/'SEKRET';data={'niefinitywny':b'{"x":1e400}','constant':b'{"x":NaN}','utf8':b'\xff'}
 p.write_bytes(b' '*((20*1024*1024)+1) if kind=='oversize' else data[kind]);r=cli(p)
 assert r.returncode==2 and json.loads(r.stdout)['status']=='nieznany' and 'SEKRET' not in r.stdout+r.stderr
