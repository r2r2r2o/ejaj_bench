"""B136: nieznane kluczowe wartości nie udają stwierdzenia różnic."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import subprocess
import sys

import pytest
from localbench import runspec
from localbench.config import ModelConfig,Settings
from localbench.tasks import get_task
from tools.audits.runspec_pair_audit import audit_runspec_pair

CORE=('schema_version','app_version','scoring','model','settings','planned_keys','prompts')
CLI=Path(__file__).resolve().parents[1]/'tools'/'audyt_para_runspec.py'


def rehash(doc):
    doc['spec_id']=hashlib.sha256(json.dumps({k:doc[k] for k in CORE},sort_keys=True,ensure_ascii=False,default=str).encode()).hexdigest()
    return doc


# Od schema_version 3 tożsamość ZESTAWU UŻYTEGO liczy się z `tasks`, dlatego
# fikcyjna migawka rejestru musi nosić sygnatury per zadanie, nie tylko etykietę.
MANIFEST_FIKCYJNY={'task_count':1786,'interface_version':'task-spec-v3','content_hash':'a'*64,
                   'rubric_hash':'b'*64,'set_hash':'c'*64,'set_label':'FIKCYJNY','grader_version':'FAKE',
                   'tasks':{k:{'content':'a'*64,'rubric':'b'*64}
                            for k in ('wiedza-stolice','mat-godzina')}}


@pytest.fixture
def valid(monkeypatch):
    monkeypatch.setattr(runspec,'_registry_snapshot',lambda:MANIFEST_FIKCYJNY)
    return runspec.build_runspec(model=ModelConfig(name='SEKRET_MODEL',base_url='http://SEKRET'),
        settings=Settings(),tasks=[get_task('wiedza-stolice'),get_task('mat-godzina')],
        cs_compile=False,max_tokens_cap=1000,concurrency=1,shuffle=False,shuffle_seed=17).as_dict()


@pytest.mark.parametrize('location,value',[
    ('app_version',None), ('app_version',''),
    ('model.name',None),('model.name','  '),
    ('scoring.planned_task_count',None),('scoring.planned_task_count',True),('scoring.planned_task_count',0),
    ('scoring.plan_rubric_hash',None),('scoring.plan_rubric_hash','not-a-hash'),
    ('scoring.plan_content_hash','A'*64),('scoring.plan_set_hash',8),
    ('scoring.interface_version',None),('scoring.plan_set_label',''),('scoring.grader_version',False),
    # POCHODZENIE nie jest w rdzeniu (nie da się go „naprawić" rehashem), ale
    # jeśli już jest w dokumencie, musi być pełne i poprawnego typu.
    ('registry.task_count',0),('registry.set_hash','nie-skrot'),
    ('settings.v3_protocol',None),('settings.v3_protocol','future-unknown'),
    ('settings.v3_interface_version','inny'),('settings.execution_mode',''),
    ('settings.v3_calibration_status',None),('settings.v3_parallel_policy',[]),
    ('settings.v3_self_grade_protocol',None),
    ('settings.concurrency',True),('settings.concurrency',0),('settings.max_tokens_cap',0),
    ('settings.shuffle',1),('settings.cs_compile','false'),('settings.reset_context_per_task',None),
    ('settings.unsafe_override',1),('settings.seed',False),('settings.shuffle_seed',1.5),
    ('prompt.system',None),('prompt.user',None),('prompt.max_tokens',False),('prompt.max_tokens',0),
    ('prompt.v3',None),('v3.key','INNY_KLUCZ'),('v3.interface_version','inny'),
])
def test_rownie_wadliwe_samohashowane_dokumenty_sa_nieznane(valid,location,value):
    doc=deepcopy(valid);parts=location.split('.')
    if parts[0]=='prompt':
        doc['prompts'][doc['planned_keys'][0]][parts[1]]=value
    elif parts[0]=='v3':
        doc['prompts'][doc['planned_keys'][0]]['v3'][parts[1]]=value
    elif len(parts)==1:doc[parts[0]]=value
    else:doc[parts[0]][parts[1]]=value
    rehash(doc)
    expected_integrity = 'nieznany' if location == 'app_version' and value is None else 'zgodny'
    assert runspec.verify_runspec_integrity(doc)['status']==expected_integrity
    result=audit_runspec_pair(doc,deepcopy(doc))
    assert result['status']=='nieznany'
    assert 'SEKRET' not in json.dumps(result)


def test_null_moze_byc_prawidlowy_dla_pomocniczych_pol(valid):
    doc=deepcopy(valid);doc['settings']['seed']=None;doc['settings']['shuffle_seed']=None
    for p in doc['prompts'].values():
        p['seed']=p['temperature']=p['stop']=p['json_schema']=None
    rehash(doc);assert audit_runspec_pair(doc,deepcopy(doc))['status']=='brak_wykrytych_roznic'


def test_cli_odmawia_null_w_polu_krytycznym_bez_tresci(valid,tmp_path):
    doc=deepcopy(valid);doc['scoring']['plan_rubric_hash']=None;rehash(doc)
    a=tmp_path/'SEKRET_A';b=tmp_path/'SEKRET_B'
    for p in (a,b):p.write_text(json.dumps(doc),encoding='utf8')
    r=subprocess.run([sys.executable,str(CLI),str(a),str(b)],capture_output=True,text=True,timeout=20)
    assert r.returncode==2 and json.loads(r.stdout)['status']=='nieznany'
    assert 'SEKRET' not in r.stdout+r.stderr
