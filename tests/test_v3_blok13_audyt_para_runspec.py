"""B133: tylko sygnaly różnic, nie decyzja o porównywalności."""
from copy import deepcopy
import hashlib,json,subprocess,sys
from pathlib import Path
import pytest
from tools.audits.runspec_pair_audit import audit_runspec_pair
from localbench import runspec
from localbench.config import ModelConfig,Settings
from localbench.tasks import get_task

CLI=Path(__file__).resolve().parents[1]/'tools'/'audyt_para_runspec.py'
CORE=('schema_version','app_version','scoring','model','settings','planned_keys','prompts')

def rehash(doc):
    doc['spec_id']=hashlib.sha256(json.dumps({k:doc[k] for k in CORE},sort_keys=True,ensure_ascii=False,default=str).encode('utf8')).hexdigest()
    return doc

MANIFEST_FIKCYJNY={'task_count':2,'interface_version':'task-spec-v3','content_hash':'a'*64,'rubric_hash':'b'*64,
 'set_hash':'c'*64,'set_label':'ts-fake','grader_version':'FAKE',
 'tasks':{k:{'content':'a'*64,'rubric':'b'*64} for k in ('wiedza-stolice','mat-godzina')}}

@pytest.fixture
def pair(monkeypatch):
    monkeypatch.setattr(runspec,'_registry_snapshot',lambda:MANIFEST_FIKCYJNY)
    ts=[get_task('wiedza-stolice'),get_task('mat-godzina')]
    def make(model):return runspec.build_runspec(model=ModelConfig(name=model,base_url='http://SEKRET'),settings=Settings(),tasks=ts,cs_compile=False,max_tokens_cap=1000,concurrency=1,shuffle=False,shuffle_seed=17).as_dict()
    return make('model-A-SEKRET'),make('model-B-SEKRET')


def test_inne_id_tylko_z_powodu_modelu_to_brak_sygnalu(pair):
    a,b=pair;before=deepcopy(pair);assert a['spec_id']!=b['spec_id']
    result=audit_runspec_pair(a,b)
    assert result['status']=='brak_wykrytych_roznic' and result['roznice']['model'] is True
    assert result['roznice']['pozostale'] is False
    assert pair==before
    text=json.dumps(result,ensure_ascii=False)
    assert 'SEKRET' not in text and all(k not in text for k in a['planned_keys'])
    assert 'nie dowodzi' in result['zastrzezenie'].lower()


@pytest.mark.parametrize('kind',['settings','scoring','app_version','order','prompt','removed','typed_bool_int','typed_int_float'])
def test_rozne_zgodne_plany_sa_sygnalami(pair,kind):
    a,b=pair; key=b['planned_keys'][0]
    if kind=='settings':b['settings']['v3_protocol']=('two-channel-default'
        if a['settings']['v3_protocol']=='legacy-single-channel' else 'legacy-single-channel')
    if kind=='scoring':b['scoring']['plan_rubric_hash']='f'*64
    if kind=='app_version':b['app_version']+='-inna'
    if kind=='order':b['planned_keys'].reverse()
    if kind=='prompt':b['prompts'][key]['user']+=' zmieniony'
    if kind=='removed':b['planned_keys'].remove(key);b['prompts'].pop(key)
    if kind=='typed_bool_int':a['settings']['TEST']=True;b['settings']['TEST']=1
    if kind=='typed_int_float':a['settings']['TEST']=1;b['settings']['TEST']=1.0
    rehash(a);rehash(b);r=audit_runspec_pair(a,b)
    assert r['status']=='roznice' and r['roznice']['pozostale'] is True
    if kind=='order':assert r['roznice']['kolejnosc_planu'] is True
    if kind=='prompt':assert r['roznice']['inne_prompty_wspolne']==1
    if kind=='removed':assert r['roznice']['tylko_a']==1 and r['roznice']['tylko_b']==0


def test_zepsuty_hash_i_niepelne_nie_sa_brakiem_roznic(pair):
    a,b=pair;b['settings']['seed']=123
    assert audit_runspec_pair(a,b)['status']=='nieznany'
    b=deepcopy(a);b['planned_keys'].append(b['planned_keys'][0]);rehash(b)
    assert audit_runspec_pair(a,b)['status']=='nieznany'
    b=deepcopy(a);b['prompts'][b['planned_keys'][0]].pop('user');rehash(b)
    assert audit_runspec_pair(a,b)['status']=='nieznany'
    b=deepcopy(a);b['prompts'].pop(b['planned_keys'][0]);rehash(b)
    assert audit_runspec_pair(a,b)['status']=='nieznany'


def cli(a,b):return subprocess.run([sys.executable,str(CLI),str(a),str(b)],capture_output=True,text=True,timeout=20)


def test_cli_sukces_roznice_i_brak_odbicia_tresci(pair,tmp_path):
    a,b=pair;pa=tmp_path/'SEKRET_SCIEZKA_A';pb=tmp_path/'SEKRET_SCIEZKA_B'
    pa.write_text(json.dumps(a));pb.write_text(json.dumps(b));r=cli(pa,pb)
    assert r.returncode==0 and 'SEKRET' not in r.stdout+r.stderr
    b['settings']['temperature']=.8;rehash(b);pb.write_text(json.dumps(b));r=cli(pa,pb)
    assert r.returncode==1 and json.loads(r.stdout)['status']=='roznice' and 'SEKRET' not in r.stdout+r.stderr


@pytest.mark.parametrize('raw',[b'{"x":1,"x":2}',b'\xff',b'{"x":NaN}',b'{"x":1e400}',b'{bad'])
def test_cli_odrzuca_bledy_bez_tresci(pair,tmp_path,raw):
    a,_=pair;pa=tmp_path/'SEKRET_SCIEZKA_A';pb=tmp_path/'SEKRET_SCIEZKA_B'
    pa.write_text(json.dumps(a));pb.write_bytes(raw);r=cli(pa,pb)
    assert r.returncode==2 and json.loads(r.stdout)['status']=='nieznany'
    assert 'SEKRET' not in r.stdout+r.stderr


def test_cli_limit_rozmiaru(pair,tmp_path):
    a,_=pair;pa=tmp_path/'a';pb=tmp_path/'b';pa.write_text(json.dumps(a));pb.write_bytes(b' '*((20*1024*1024)+1))
    r=cli(pa,pb);assert r.returncode==2 and json.loads(r.stdout)['status']=='nieznany'


def test_ochrona_obiektow_niekanonicznych_i_pustych(pair):
    a,b=pair
    for bad in (None, {}, {'schema_version':2}, [], 'tekst'):
        assert audit_runspec_pair(a,bad)['status']=='nieznany'
    b['states']={'sekret':float('nan')}
    assert audit_runspec_pair(a,b)['status']=='nieznany'
    b=deepcopy(a);b['settings'].pop('v3_protocol');rehash(b)
    assert audit_runspec_pair(a,b)['status']=='nieznany'


def test_niehaszowane_states_nie_sa_porownywane(pair):
    a,b=pair;a['states']={'klucz':'pending'};b['states']={'klucz':'scored'}
    r=audit_runspec_pair(a,b)
    assert r['status']=='brak_wykrytych_roznic' and 'niehashowane states' in r['zastrzezenie']


def test_model_rowniez_moze_byc_identical(pair):
    a,_=pair;b=deepcopy(a)
    r=audit_runspec_pair(a,b)
    assert r['status']=='brak_wykrytych_roznic' and r['roznice']['model'] is False
