"""B125: nie podpisywać jako udanego zapisu niespójnej treści RunSpec."""
import dataclasses
import hashlib
import json
import pytest
from localbench.runspec import RunSpec, SCHEMA_VERSION, save_runspec, verify_runspec_integrity


def spec_for(*, model=None, scoring=None):
    core={'schema_version':SCHEMA_VERSION,'app_version':'fiction','scoring':scoring or {},
          'model':model or {},'settings':{},'planned_keys':['k'],'prompts':{'k':{'user':'syntetyczny'}}}
    digest=hashlib.sha256(json.dumps(core,sort_keys=True,ensure_ascii=False,default=str).encode('utf-8')).hexdigest()
    return RunSpec(schema_version=SCHEMA_VERSION,app_version='fiction',scoring=core['scoring'],
                   model=core['model'],settings=core['settings'],planned_keys=('k',),
                   prompts=core['prompts'],spec_id=digest)


def test_poprawny_zapis_ma_ten_sam_json_i_weryfikowalny_hash(tmp_path):
    s=spec_for();p=tmp_path/'spec.json'
    expected=json.dumps(s.as_dict(),ensure_ascii=False,indent=1,default=str)
    assert save_runspec(s,str(p)) is True
    assert p.read_text(encoding='utf-8')==expected
    assert verify_runspec_integrity(json.loads(p.read_text(encoding='utf-8')))['status']=='zgodny'


@pytest.mark.parametrize('field', ['prompts','model','settings','scoring'])
def test_zmiana_w_zagniezdzonym_rdzeniu_odmowiona_bez_nadpisania(tmp_path,field):
    s=spec_for();p=tmp_path/'spec.json';p.write_text('WAZNY_POPRZEDNI_PLIK',encoding='utf-8')
    getattr(s,field)['MUTACJA']='fikcyjna'
    assert save_runspec(s,str(p)) is False
    assert p.read_text(encoding='utf-8')=='WAZNY_POPRZEDNI_PLIK'
    assert not (tmp_path/'spec.json.tmp').exists()


def test_niepoprawny_hash_i_cykl_odmowione_bez_zapisu(tmp_path):
    s=spec_for();p=tmp_path/'x.json'
    assert save_runspec(dataclasses.replace(s,spec_id='0'*64),str(p)) is False
    assert not p.exists()
    s.prompts['cykl']=s.prompts
    assert save_runspec(s,str(p)) is False
    assert not p.exists()


def test_normalizacja_kluczy_json_moze_zmienic_porządek_hasza(tmp_path):
    # Python sortuje klucze liczbowe 2 < 10, lecz po odczycie JSON są to
    # stringi '10' < '2'. Stary zapis mógł zwrócić True dla niespójnego pliku.
    s=spec_for(scoring={2:'x',10:'y'})
    assert verify_runspec_integrity(s.as_dict())['status']=='zgodny'
    p=tmp_path/'spec.json'
    assert save_runspec(s,str(p)) is False and not p.exists()


def test_rdzen_niezgodny_nie_dociera_do_writera(monkeypatch,tmp_path):
    from localbench import result_store
    calls=[]
    monkeypatch.setattr(result_store,'zapisz_runspec',lambda *args: calls.append(args) or True)
    s=spec_for();s.prompts['k']['user']='zmieniony'
    assert save_runspec(s,str(tmp_path/'x.json')) is False and calls==[]


def test_states_poza_rdzeniem_nie_oznacza_pelnej_integralnosci(tmp_path):
    s=dataclasses.replace(spec_for(),states=('inne_stany',))
    p=tmp_path/'x.json';assert save_runspec(s,str(p)) is True
    result=verify_runspec_integrity(json.loads(p.read_text()))
    assert result['status']=='zgodny' and 'states' in result['niechronione_pola']


def test_wyjatek_materializacji_nie_nadpisuje_pliku(tmp_path):
    class Broken:
        def __str__(self):raise RuntimeError('fikcyjny błąd')
    s=spec_for();s.prompts['obiekt']=Broken()
    p=tmp_path/'x.json';p.write_text('pierwotny',encoding='utf-8')
    assert save_runspec(s,str(p)) is False
    assert p.read_text(encoding='utf-8')=='pierwotny'


def test_zmienny_str_jest_materializowany_jeden_raz(tmp_path):
    class Toggle:
        def __init__(self):self.calls=0
        def __str__(self):
            self.calls+=1
            return 'pierwszy' if self.calls==1 else 'nastepny'
    obj=Toggle();s=spec_for(model={'nietypowe':obj});obj.calls=0
    p=tmp_path/'x.json';assert save_runspec(s,str(p)) is True
    assert obj.calls==1
    assert verify_runspec_integrity(json.loads(p.read_text()))['status']=='zgodny'
