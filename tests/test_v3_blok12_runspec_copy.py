"""Ochronna kopia podstawowych kontenerów as_dict; nie pełna niemutowalność."""
import hashlib
import json
import threading
from localbench.runspec import RunSpec, SCHEMA_VERSION, verify_runspec_integrity


def make():
    # SCHEMA_VERSION, nie literał: `verify_runspec_integrity` odmawia orzekania
    # o dokumentach v2 (ich `spec_id` liczono z globalnego skrótu rejestru), a
    # tu chodzi o kopię zagnieżdżonych kontenerów, nie o wersję schematu.
    core={'schema_version':SCHEMA_VERSION,'app_version':'1','scoring':{'nested':{'x':[1]}},
          'model':{'nested':{'x':[2]}},'settings':{'nested':{'x':[3]}},
          'planned_keys':['k'],'prompts':{'k':{'user':'start','schema':{'list':[4]}}}}
    h=hashlib.sha256(json.dumps(core,sort_keys=True,ensure_ascii=False,default=str).encode()).hexdigest()
    return RunSpec(spec_id=h,**{**core,'planned_keys':tuple(core['planned_keys'])})


def test_nested_json_export_mutation_cannot_alter_spec_or_hash():
    spec=make();out=spec.as_dict();assert verify_runspec_integrity(out)['status']=='zgodny'
    out['prompts']['k']['user']='bad';out['prompts']['k']['schema']['list'].append(5)
    for field in ('scoring','model','settings'):out[field]['nested']['x'].append(99)
    assert spec.prompts['k']['user']=='start' and spec.prompts['k']['schema']['list']==[4]
    assert all(spec.__dict__[field]['nested']['x'][-1]!=99 for field in ('scoring','model','settings'))
    assert verify_runspec_integrity(spec.as_dict())['status']=='zgodny'
    assert verify_runspec_integrity(out)['status']=='niezgodny'


def test_direct_nested_mutation_is_still_possible_and_detectable():
    spec=make();spec.prompts['k']['user']='changed'
    assert verify_runspec_integrity(spec.as_dict())['status']=='niezgodny'


def test_opaque_uncopyable_object_is_preserved_without_new_failure():
    # Funkcja json.dumps(default=str) dopuszcza obiekty inne niż JSON.
    lock=threading.Lock();spec=make();spec.prompts['k']['opaque']=lock
    out=spec.as_dict()
    assert out['prompts']['k']['opaque'] is lock
    assert json.dumps(out,default=str)


def test_cycles_and_aliases_are_preserved_without_mutating_source():
    spec=make();shared=[];shared.append(shared)
    spec.prompts['k']['x']=shared;spec.prompts['k']['y']=shared
    out=spec.as_dict();v=out['prompts']['k']['x']
    assert v is out['prompts']['k']['y'] and v is v[0] and v is not shared
    v.append(4);assert len(shared)==1
