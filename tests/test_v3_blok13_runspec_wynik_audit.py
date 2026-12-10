"""B139: fikcyjny wynik i RunSpec to deklaracje, nie dowód pochodzenia."""
import hashlib,json,subprocess,sys
from copy import deepcopy
from pathlib import Path
import pytest
from localbench import runspec
from localbench.config import ModelConfig,Settings
from localbench.tasks import get_task
from tools.audits.runspec_result_audit import audit_runspec_result

CLI=Path(__file__).resolve().parents[1]/'tools'/'audyt_runspec_wynik.py'
CORE=('schema_version','app_version','scoring','model','settings','planned_keys','prompts')
def rehash(spec):
 spec['spec_id']=hashlib.sha256(json.dumps({k:spec[k] for k in CORE},sort_keys=True,ensure_ascii=False,default=str).encode()).hexdigest()

# Migawka rejestru (POCHODZENIE + sygnatury per zadanie). Od schema_version 3
# `build_runspec` liczy tożsamość ZESTAWU UŻYTEGO z `tasks`, więc sama etykieta
# zbioru już nie wystarcza — bez tej tabeli RunSpec odmawiałby budowania.
MANIFEST_FIKCYJNY={'task_count':2,'interface_version':'task-spec-v3','content_hash':'a'*64,
 'rubric_hash':'b'*64,'set_hash':'c'*64,'set_label':'FAKE','grader_version':'FAKE',
 'tasks':{k:{'content':'a'*64,'rubric':'b'*64} for k in ('wiedza-stolice','mat-godzina')}}

@pytest.fixture
def valid(monkeypatch):
 monkeypatch.setattr(runspec,'_registry_snapshot',lambda:MANIFEST_FIKCYJNY)
 built=runspec.build_runspec(model=ModelConfig(name='SEKRET_MODEL',base_url='http://SEKRET'),settings=Settings(),tasks=[get_task('wiedza-stolice'),get_task('mat-godzina')],cs_compile=False,max_tokens_cap=1000,concurrency=1,shuffle=False,shuffle_seed=17)
 spec=built.as_dict(); rows=[{'key':k,'score':.5,'level':spec['prompts'][k]['v3']['level']} for k in spec['planned_keys']]
 result={'models':[{'name':'SEKRET_MODEL','quality':{'run_spec_id':spec['spec_id'],'run_spec_ref':built.ref('SEKRET_SCIEZKA'),'planned_keys':list(spec['planned_keys']),'tasks':rows}}]}
 return spec,result


def test_zgodne_deklaracje_nie_dowodza_pochodzenia(valid):
 spec,result=valid;before=deepcopy(valid);out=audit_runspec_result(spec,result)
 assert out['status']=='zgodne_deklaracje' and 'nie dowodzi' in out['zastrzezenie'].lower()
 assert valid==before
 assert 'SEKRET' not in json.dumps(out,ensure_ascii=False) and all(k not in json.dumps(out) for k in spec['planned_keys'])

@pytest.mark.parametrize('field',['run_spec_id','schema_version','planned_count',
 'plan_set_label','plan_set_hash','grader_version','registry_set_label'])
def test_konflikt_ref(valid,field):
 spec,result=valid;ref=result['models'][0]['quality']['run_spec_ref'];ref[field]='Inna' if field not in ('schema_version','planned_count') else 999
 assert audit_runspec_result(spec,result)['status']=='roznice'

@pytest.mark.parametrize('field',['run_spec_id','schema_version','planned_count',
 'plan_set_label','plan_set_hash','grader_version','registry_set_label'])
def test_brak_ref(valid,field):
 spec,result=valid;result['models'][0]['quality']['run_spec_ref'].pop(field)
 assert audit_runspec_result(spec,result)['status']=='niepelne_dane'

@pytest.mark.parametrize('mutation,expected',[
 ('bad-id','roznice'),('missing-id','niepelne_dane'),('reverse','roznice'),('bad-plan','niepelne_dane'),
 ('duplicate-plan','roznice'),('missing-task','niepelne_dane'),('duplicate-task','roznice'),
 ('extra-task','roznice'),('bad-task','niepelne_dane'),('missing-level','niepelne_dane'),
 ('level-frac','niepelne_dane'),('level-different','roznice'),('error','niepelne_dane'),
 ('non-list-tasks','niepelne_dane'),('no-quality','niepelne_dane'),('no-models','niepelne_dane')])
def test_rozne_stany(valid,mutation,expected):
 spec,doc=valid;q=doc['models'][0]['quality'];rows=q['tasks'];key=rows[0]['key']
 if mutation=='bad-id':q['run_spec_id']='f'*64
 if mutation=='missing-id':q.pop('run_spec_id')
 if mutation=='reverse':q['planned_keys'].reverse()
 if mutation=='bad-plan':q['planned_keys']=None
 if mutation=='duplicate-plan':q['planned_keys'].append(q['planned_keys'][0])
 if mutation=='missing-task':rows.pop()
 if mutation=='duplicate-task':rows.append(deepcopy(rows[0]))
 if mutation=='extra-task':rows.append({'key':'SEKRET_EXTRA','score':1,'level':2})
 if mutation=='bad-task':rows.append({'key':None,'level':2})
 if mutation=='missing-level':rows[0].pop('level')
 if mutation=='level-frac':rows[0]['level']=1.9
 if mutation=='level-different':rows[0]['level']=2 if rows[0]['level']!=2 else 3
 if mutation=='error':rows[0]['error']=True
 if mutation=='non-list-tasks':q['tasks']=None
 if mutation=='no-quality':doc['models'][0].pop('quality')
 if mutation=='no-models':doc.pop('models')
 out=audit_runspec_result(spec,doc);assert out['status']==expected
 assert 'SEKRET' not in json.dumps(out)

@pytest.mark.parametrize('bad',[None,True,0,7,1.9,'2'])
def test_samohashowany_plan_z_wadliwym_level_nieznany(valid,bad):
 spec,doc=valid;spec['prompts'][spec['planned_keys'][0]]['v3']['level']=bad;rehash(spec)
 assert audit_runspec_result(spec,doc)['status']=='nieznany'


@pytest.mark.parametrize('name,status',[('INNY_MODEL','roznice'),(None,'niepelne_dane'),('', 'niepelne_dane')])
def test_nazwa_modelu_w_deklaracji(valid,name,status):
 spec,doc=valid;doc['models'][0]['name']=name
 assert audit_runspec_result(spec,doc)['status']==status


def test_konflikt_ma_priorytet_nad_niepelnością(valid):
 spec,doc=valid;q=doc['models'][0]['quality'];q['tasks'].pop();q['run_spec_id']='f'*64
 out=audit_runspec_result(spec,doc);assert out['status']=='roznice' and out['niepelne_dane']


def test_indeks_modelu_i_wadliwy_hash(valid):
 spec,doc=valid;doc['models'].append(deepcopy(doc['models'][0]))
 assert audit_runspec_result(spec,doc)['status']=='niepelne_dane'
 assert audit_runspec_result(spec,doc,model_index=1)['status']=='zgodne_deklaracje'
 assert audit_runspec_result(spec,doc,model_index=2)['status']=='niepelne_dane'
 assert audit_runspec_result(spec,doc,model_index=True)['status']=='niepelne_dane'
 spec['app_version']+='bad';assert audit_runspec_result(spec,doc,model_index=0)['status']=='nieznany'


def cli(a,b,*extra):return subprocess.run([sys.executable,str(CLI),str(a),str(b),*extra],capture_output=True,text=True,timeout=20)
def test_cli_kody_i_nie_wypisuje_sekretow(valid,tmp_path):
 spec,doc=valid;a=tmp_path/'SEKRET_1';b=tmp_path/'SEKRET_2';a.write_text(json.dumps(spec));b.write_text(json.dumps(doc));r=cli(a,b)
 assert r.returncode==0 and 'SEKRET' not in r.stdout+r.stderr
 doc['models'][0]['quality']['tasks'][0]['level']=6;b.write_text(json.dumps(doc));r=cli(a,b)
 assert r.returncode==1 and 'SEKRET' not in r.stdout+r.stderr
 b.write_text('{"x":1,"x":2}');r=cli(a,b);assert r.returncode==2 and 'SEKRET' not in r.stdout+r.stderr

def test_cli_invalid_index_does_not_echo_user_input(valid,tmp_path):
 spec,doc=valid;a=tmp_path/'a';b=tmp_path/'b';a.write_text(json.dumps(spec));b.write_text(json.dumps(doc))
 r=cli(a,b,'--model-index','SEKRET_INDEKS')
 assert r.returncode==2 and json.loads(r.stdout)['status']=='nieznany'
 assert 'SEKRET' not in r.stdout+r.stderr


@pytest.mark.parametrize('kind',['inf','constant','utf8','oversize'])
def test_cli_zly_json(valid,tmp_path,kind):
 raw={'inf':b'{"x":1e400}','constant':b'{"x":NaN}','utf8':b'\xff'}
 spec,_=valid;a=tmp_path/'SEKRET_1';b=tmp_path/'SEKRET_2';a.write_text(json.dumps(spec))
 b.write_bytes(b' '*((20*1024*1024)+1) if kind=='oversize' else raw[kind]);r=cli(a,b)
 assert r.returncode==2 and 'SEKRET' not in r.stdout+r.stderr
