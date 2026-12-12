"""Celowane regresje bloku 9: diagnostyka bez wpływu na scoring/ranking."""
from copy import deepcopy
from typing import Any

import pytest


def test_diagnostyka_protokolu_ujawnia_mozliwe_nadpisanie_po_resume_bez_zmiany_porownania():
    from localbench.tasks import TASKS
    from localbench.v3.classification import capability_group
    from localbench.v3.reporter import comparison_report, comparison_markdown
    keys=[t.key for t in TASKS if capability_group(t.domain)=='logika_rozumowanie'][:80]
    def model(name,base):
        rows=[{'key':key,'level':1,'score':base+(.1 if i%2 and name=='A' else 0)} for i,key in enumerate(keys)]
        return {'name':name,'quality':{'tasks':rows}}
    doc={'models':[model('A',.7),model('B',.1)]}
    original=comparison_report(doc)
    m=deepcopy(doc)
    a,b=m['models']
    a['quality']['v3']={'protocol':'two-channel-default','two_channel_enabled':True}
    for r in a['quality']['tasks']:r['v3_enabled']=False
    # Błąd warstwy ma domyślne False i nie jest dowodem trybu legacy.
    a['quality']['tasks'][0]['v3_error']='blad diagnostyki'
    a['quality']['tasks'][1]['v3_enabled']=True
    a['quality']['tasks'][2]['v3_enabled']='false'
    b['quality']['v3']={'protocol':'legacy-single-channel','two_channel_enabled':False}
    for r in b['quality']['tasks']:r['v3_enabled']=False
    result=comparison_report(m)
    assert result['ogolem']==original['ogolem'] and result['grupy']==original['grupy']
    assert original['ogolem']['statistical_gate_passed'] and original['grupy'][0]['statistical_gate_passed']
    assert not original['ogolem']['publishable'] and not original['grupy'][0]['publishable']
    da=result['diagnostyka_protokolu']['A'];db=result['diagnostyka_protokolu']['B']
    assert da['v3_true']==1 and da['v3_false']==77 and da['nieznane']==2
    assert da['sprzeczne_z_deklaracja']==77
    assert db['v3_false']==80 and db['sprzeczne_z_deklaracja']==0
    md=comparison_markdown(m,precomputed=result)
    assert 'sprzecznych deklaracji' in md and '77' in md


def test_diagnostyka_nie_wyciaga_wieku_protokolu_z_biezacego_srodowiska(monkeypatch):
    from localbench.v3.reporter import comparison_report
    m={'name':'A','quality':{'tasks':[{'key':'x','level':1,'score':1.,'v3_enabled':True}]}}
    doc={'models':[m]}
    monkeypatch.setenv('LOCALBENCH_V3','0');a=comparison_report(doc)
    monkeypatch.setenv('LOCALBENCH_V3','1');b=comparison_report(doc)
    assert a['protokol_w_danych']==b['protokol_w_danych']=={'A':'nieznany'}
    assert a['diagnostyka_protokolu']==b['diagnostyka_protokolu']
    assert a['diagnostyka_protokolu']['A']['sprzeczne_z_deklaracja'] is None


def test_flagi_obciecia_nie_zmieniaja_ocen_i_odzwierciedlaja_zapytanie():
    import json
    from dataclasses import replace
    from types import SimpleNamespace
    from localbench.tasks import get_task
    from localbench.v3.spec import TaskSpec
    from localbench.v3.self_grade import run_channel_a, run_self_grade
    spec=TaskSpec.from_task(get_task('wiedza-stolice'))
    # Wzorzec z taska jest krótki; wydłużony prompt dotyka wyłącznie kopii TaskSpec.
    spec=replace(spec,prompt='Q'*1801)
    class Client:
        def __init__(self):self.prompts=[]
        def reset_context(self):return {'slots_total':1,'slots_erased':1,'slots_erase_confirmed':True}
        def chat(self,model,messages,**kwargs):
            self.prompts.append(messages[1]['content'])
            if messages[0]['content'].startswith('LOCALBENCH_V3_CHANNEL_A'):
                return SimpleNamespace(text=json.dumps({'wynik':'a'*601,'pewnosc':.5}))
            return SimpleNamespace(text='{"ocena_1":80,"ocena_2":50,"ocena_3":10}')
    c=Client();model=SimpleNamespace(name='mock');settings=SimpleNamespace(seed=2)
    a=run_channel_a(c,model,settings,spec,'B'*4001)
    assert a['channel_a_input_b_truncated'] and a['channel_a_answer_truncated']
    assert a['channel_a_answer_original_chars']>600 and a['channel_a_valid']
    assert 'obcieto' in c.prompts[0] and 'obcieto' in a['channel_a_answer']
    sg=run_self_grade(c,model,settings,spec,'B'*2201)
    assert sg.input_chars['zadanie']==1801 and sg.input_chars['wlasna']==2201
    assert sg.input_truncated['zadanie'] and sg.input_truncated['wlasna']
    assert not sg.input_truncated['wzorzec'] and not sg.input_truncated['kontrola']
    assert not sg.error and sg.self_grade_pct is not None and sg.weight_in_ranking==0
    assert sg.as_record()['self_grade_input_truncated']==sg.input_truncated
    assert c.prompts[1].count('obcieto')>=2


@pytest.mark.parametrize(
    ("server_kind", "effort", "expected_regular", "expected_self_grade", "expected_budget"),
    [
        ("llama.cpp", None, (180, None), (692, 512), 512),
        ("openai", None, (180, None), (692, None), 512),
        ("llama.cpp", "medium", (1204, 1024), (1204, 1024), 1024),
        ("llama.cpp", "none", (180, None), (180, None), 0),
    ],
)
def test_samoocena_ma_osobna_rezerwe_domyslna(
    monkeypatch: pytest.MonkeyPatch,
    server_kind: str,
    effort: str | None,
    expected_regular: tuple[int, int | None],
    expected_self_grade: tuple[int, int | None],
    expected_budget: int,
) -> None:
    from types import SimpleNamespace

    from localbench.client import LLMClient
    from localbench.config import ModelConfig, Settings, settings_snapshot
    from localbench.tasks import get_task
    from localbench.v3.self_grade import V3_SELF_GRADE_SYSTEM, run_v3_layer
    from localbench.v3.spec import TaskSpec

    monkeypatch.setenv("LOCALBENCH_V3", "1")
    client = LLMClient("http://localhost:8080", reasoning_effort=effort)
    monkeypatch.setattr(client, "_server_kind", server_kind)
    monkeypatch.setattr(client, "use_v0", False)
    monkeypatch.setattr(client, "reset_context", lambda: {})
    payloads: list[dict[str, Any]] = []

    def post(url: str, *, json: dict[str, Any], **_kwargs: Any) -> SimpleNamespace:
        assert url.endswith("/v1/chat/completions")
        payloads.append(json)
        if json["messages"][0]["content"] == V3_SELF_GRADE_SYSTEM:
            answer = '{"ocena_1":100,"ocena_2":100,"ocena_3":100}'
        else:
            answer = '{"wynik":43,"pewnosc":1}'
        return SimpleNamespace(
            status_code=200,
            json=lambda: {"choices": [{"message": {"content": answer}, "finish_reason": "stop"}]},
        )

    monkeypatch.setattr(client._session, "post", post)
    settings = Settings(reasoning_effort=effort)
    client.chat("mock", [{"role": "user", "content": "Podaj wynik"}], max_tokens=180, stream=False)
    spec = TaskSpec.from_task(get_task("basic-dodawanie"))
    result = run_v3_layer(client, ModelConfig(name="mock"), settings, spec, "43")
    assert result["self_grade_pct"] == 100
    assert result["self_grade_weight_in_ranking"] == 0
    assert [(p["max_tokens"], p.get("reasoning_budget_tokens")) for p in payloads] == [
        expected_regular, expected_regular, expected_self_grade,
    ]
    assert [p.get("reasoning_effort") for p in payloads] == [effort] * 3
    snapshot = settings_snapshot(settings)
    assert snapshot["v3_self_grade_max_tokens"] == expected_self_grade[0]
    assert snapshot["v3_self_grade_reasoning_budget_tokens"] == expected_budget


def test_podpis_ci_i_ostrzezenie_o_korekcie_nie_udaja_gwarancji():
    from localbench.tasks import TASKS
    from localbench.v3.reporter import comparison_report, comparison_markdown
    rows=[{'key':t.key,'level':1,'score':.5} for t in TASKS[:2]]
    doc={'models':[{'name':'A','quality':{'tasks':rows}},
                   {'name':'B','quality':{'tasks':rows}}]}
    result=comparison_report(doc); md=comparison_markdown(doc,precomputed=result)
    assert 'CI (ogółem 95%, grupy skorygowane)' in md
    assert 'sama go nie gwarantuje' in md
    assert result['korekta_grup']['metoda']=='bonferroni'


def test_hash_runspec_diagnostyka_wykrywa_mutacje_bez_udawania_autentycznosci():
    import hashlib,json
    from localbench.runspec import verify_runspec_integrity, SCHEMA_VERSION
    core={'schema_version':SCHEMA_VERSION,'app_version':'1','scoring':{'v':1},
          'model':{'name':'A'},'settings':{},'planned_keys':['k'],
          'prompts':{'k':{'user':'zadanie'}}}
    digest=hashlib.sha256(json.dumps(core,sort_keys=True,ensure_ascii=False,default=str).encode()).hexdigest()
    doc={**core,'spec_id':digest,'states':['pending']}
    valid=verify_runspec_integrity(doc)
    assert valid['status']=='zgodny' and valid['niechronione_pola']==['states']
    assert 'nie dowodzi autentycznosci' in valid['uwaga']
    changed=deepcopy(doc);changed['prompts']['k']['user']='inna treść'
    assert verify_runspec_integrity(changed)['status']=='niezgodny'
    changed['spec_id']=hashlib.sha256(json.dumps({k:changed[k] for k in core},sort_keys=True,ensure_ascii=False,default=str).encode()).hexdigest()
    # Nowy hash można policzyć samemu: nie wolno mylić zgodności z podpisem.
    assert verify_runspec_integrity(changed)['status']=='zgodny'
    assert verify_runspec_integrity({})['status']=='nieznany'
    assert verify_runspec_integrity({**doc,'schema_version':1})['status']=='nieznany'
    # schema_version 2 to NIE uszkodzony plik: jego `spec_id` liczył się z
    # globalnego skrótu rejestru, więc nie da się go odtworzyć obecnym kodem.
    # Odmowa musi to mówić wprost, a nie chować się za „nieznany format".
    v2 = verify_runspec_integrity({**doc, 'schema_version': 2})
    assert v2['status'] == 'nieznany' and 'schema_version 2' in v2['powod']


def test_zamrozony_dataclass_nie_zamraza_zagniezdzonych_danych():
    from localbench.runspec import RunSpec, verify_runspec_integrity, SCHEMA_VERSION
    import hashlib,json
    core={'schema_version':SCHEMA_VERSION,'app_version':'1','scoring':{},'model':{},'settings':{},
          'planned_keys':['k'],'prompts':{'k':{'user':'original'}}}
    digest=hashlib.sha256(json.dumps(core,sort_keys=True,ensure_ascii=False,default=str).encode()).hexdigest()
    spec=RunSpec(spec_id=digest,**{**core,'planned_keys':tuple(core['planned_keys'])})
    doc=spec.as_dict()
    assert verify_runspec_integrity(doc)['status']=='zgodny'
    # Eksport oddziela wbudowane kontenery, ale dataclass pozostaje płytko frozen.
    doc['prompts']['k']['user']='mutated'
    assert spec.prompts['k']['user']=='original'
    assert verify_runspec_integrity(spec.as_dict())['status']=='zgodny'
    spec.prompts['k']['user']='direct mutation'
    assert verify_runspec_integrity(spec.as_dict())['status']=='niezgodny'


def test_narzedzie_runspec_odrzuca_duplikaty_json_i_raportuje_bledy(tmp_path):
    import json,hashlib,subprocess,sys
    from pathlib import Path
    from localbench.runspec import SCHEMA_VERSION
    core={'schema_version':SCHEMA_VERSION,'app_version':'1','scoring':{},'model':{},'settings':{},
          'planned_keys':[],'prompts':{}}
    core['spec_id']=hashlib.sha256(json.dumps(core,sort_keys=True,ensure_ascii=False,default=str).encode()).hexdigest()
    p=tmp_path/'run.json';p.write_text(json.dumps(core))
    tool=str(Path(__file__).resolve().parents[1]/'tools/audyt_runspec_integrity.py')
    def run():return subprocess.run([sys.executable,tool,str(p)],capture_output=True,text=True)
    ok=run();assert ok.returncode==0 and json.loads(ok.stdout)['status']=='zgodny'
    core['app_version']='2';p.write_text(json.dumps(core));bad=run()
    assert bad.returncode==1 and json.loads(bad.stdout)['status']=='niezgodny'
    p.write_text('{"schema_version":%d,"schema_version":%d}' % (SCHEMA_VERSION, SCHEMA_VERSION))
    dup=run();assert dup.returncode==2 and json.loads(dup.stdout)['status']=='nieznany'
    assert 'duplikat' in json.loads(dup.stdout)['powod']


def test_integrity_hash_z_rzeczywistego_buildera_bez_modyfikacji_rankingu(monkeypatch):
    from types import SimpleNamespace
    import localbench.runspec as rs
    from localbench.tasks import get_task
    monkeypatch.setattr(rs,'_registry_snapshot',lambda:{
        'task_count':1,'content_hash':'a'*64,'rubric_hash':'b'*64,'set_hash':'c'*64,
        'set_label':'ts-fikcyjny',
        'tasks':{'wiedza-stolice':{'content':'d'*64,'rubric':'e'*64}}})
    spec=rs.build_runspec(model=SimpleNamespace(name='syntetyczny'),
                          settings=SimpleNamespace(seed=7,temperature=0.0),
                          tasks=[get_task('wiedza-stolice')],cs_compile=False,max_tokens_cap=128)
    assert rs.verify_runspec_integrity(spec.as_dict())['status']=='zgodny'
    # `states` nie weszły do oryginalnego rdzenia i nie są chronione hashem.
    document=spec.as_dict();document['states']=['error']
    assert rs.verify_runspec_integrity(document)['status']=='zgodny'
    document['settings']['v3_protocol']='podmieniony'
    assert rs.verify_runspec_integrity(document)['status']=='niezgodny'


def test_flaga_obciecia_zapisu_surowej_samooceny_nie_zmienia_parsowania():
    from types import SimpleNamespace
    from localbench.v3.self_grade import run_self_grade
    from localbench.v3.spec import TaskSpec
    from localbench.tasks import get_task
    spec=TaskSpec.from_task(get_task('wiedza-stolice'))
    class Client:
        def __init__(self,text):self.text=text
        def reset_context(self):return {}
        def chat(self,*args,**kwargs):return SimpleNamespace(text=self.text)
    m=SimpleNamespace(name='mock');settings=SimpleNamespace(seed=1)
    raw='{"ocena_1":1,"ocena_2":2,"ocena_3":3}'+' '*301
    result=run_self_grade(Client(raw),m,settings,spec,'tekst')
    assert not result.error and result.raw_chars==len(raw) and result.raw_truncated
    assert result.as_record()['self_grade_raw_truncated'] is True
    assert result.weight_in_ranking==0
    result=run_self_grade(Client('{}'),m,settings,spec,'tekst')
    assert result.error and result.raw_chars==2 and result.raw_truncated is False


def test_resume_odmawia_duplikatu_nazw_w_bazie(tmp_path,monkeypatch,capsys):
    import json
    from types import SimpleNamespace
    import localbench.cli as cli
    monkeypatch.setattr(cli,'_odswiez_wersje_zestawu',lambda *args:None)
    def rec(key,score):return {'key':key,'level':1,'domain':'wiedza','score':score}
    base={'models':[{'name':'A','quality':{'run_spec_id':'fake-id','planned_keys':['k1','k2','k3'],'tasks':[rec('k1',.1)]}},
                    {'name':'A','quality':{'run_spec_id':'fake-id','planned_keys':['k1','k2','k3'],'tasks':[rec('k2',.2)]}}]}
    patch={'models':[{'name':'A','quality':{'run_spec_id':'fake-id','planned_keys':['k1','k2','k3'],'tasks':[rec('k3',.3)]}}]}
    b=tmp_path/'base.json';p=tmp_path/'patch.json';o=tmp_path/'output.json'
    b.write_text(json.dumps(base));p.write_text(json.dumps(patch))
    rc=cli.cmd_resume(SimpleNamespace(base=str(b),patch=[str(p)],out=str(o),report=None,allow_legacy=True))
    assert rc==2 and 'powtarzająca się nazwa modelu' in capsys.readouterr().out
    assert not o.exists()


def test_resume_odmawia_duplikatu_nazw_w_latce(tmp_path,monkeypatch,capsys):
    import json
    from types import SimpleNamespace
    import localbench.cli as cli
    monkeypatch.setattr(cli,'_odswiez_wersje_zestawu',lambda *args:None)
    def rec(key,score):return {'key':key,'level':1,'domain':'wiedza','score':score}
    base={'models':[{'name':'A','quality':{'run_spec_id':'fake-id','planned_keys':['k1','k2','k3'],'tasks':[rec('k1',.1)]}}]}
    patch={'models':[{'name':'A','quality':{'run_spec_id':'fake-id','planned_keys':['k1','k2','k3'],'tasks':[rec('k2',.2)]}},
                     {'name':'A','quality':{'run_spec_id':'fake-id','planned_keys':['k1','k2','k3'],'tasks':[rec('k3',.3)]}}]}
    b=tmp_path/'base.json';p=tmp_path/'patch.json';o=tmp_path/'output.json'
    b.write_text(json.dumps(base));p.write_text(json.dumps(patch))
    assert cli.cmd_resume(SimpleNamespace(base=str(b),patch=[str(p)],out=str(o),report=None,allow_legacy=True))==2
    assert 'powtarzająca się nazwa modelu' in capsys.readouterr().out
    assert not o.exists()


def test_obciecia_i_cross_grade_w_eksporcie_bez_zmiany_punktacji(tmp_path):
    import csv,json
    from localbench.answers_report import build_rows,write_csv,write_details
    r={'key':'wiedza-stolice','level':1,'domain':'wiedza','score':.7,'answer':'Odpowiedź',
       'self_grade_pct':70,'self_grade_cross_pct':85,'self_grade_cumulative_pct':70,
       'self_grade_input_truncated':{'zadanie':False,'wlasna':True,'wzorzec':False,'kontrola':False},
       'self_grade_raw_truncated':True,'channel_a_input_b_truncated':True,'channel_a_answer_truncated':False}
    doc={'models':[{'name':'model','quality':{'tasks':[r]}}]}
    row=build_rows(doc)[0];assert row['score']==.7 and row['self_grade_cross_pct']==85
    path=tmp_path/'details.csv';write_csv(doc,str(path))
    with path.open(encoding='utf-8-sig',newline='') as f:csvrow=next(csv.DictReader(f,delimiter=';'))
    assert csvrow['score']=='0.7' and csvrow['self_grade_cross_pct']=='85'
    assert json.loads(csvrow['self_grade_input_truncated'])['wlasna'] is True
    assert csvrow['channel_a_input_b_truncated']=='True'
    md=tmp_path/'details.md';write_details(doc,str(md));text=md.read_text()
    assert 'Obcięto: samoocena: odpowiedź B' in text and 'parser widział całość' in text
    old={'models':[{'name':'model','quality':{'tasks':[{'key':'wiedza-stolice','score':.7}]}}]}
    write_details(old,str(md));assert 'Obcięto:' not in md.read_text()


def test_granice_brakow_unii_sa_diagnostyczne_a_nie_ci_ani_caly_plan():
    from localbench.v3.reporter import _records,_completion_bounds_union
    a={'quality':{'tasks':[{'key':'a','level':1,'score':.55},
                            {'key':'b','level':1,'score':.65}]}}
    b={'quality':{'tasks':[{'key':'a','level':1,'score':.5},
                            {'key':'b','level':1,'score':.5},
                            {'key':'c','level':1,'score':1.}]}}
    bound=_completion_bounds_union(_records(a),_records(b))
    # (0.05+0.15-1)/3 = -26.666.. pp; (+0)/3 = 6.666.. pp.
    assert bound['dolna'] <= -26.66666 and bound['gorna'] >= 6.66666
    assert bound['n_unii']==3 and 'nie CI' in bound['uwaga']
    b['quality']['tasks'][0]['level']=2
    bad=_completion_bounds_union(_records(a),_records(b))
    assert bad['dolna'] is None and bad['gorna'] is None and 'konflikt' in bad['powod']
    assert _completion_bounds_union({}, {})['dolna'] is None


def test_stary_precomputed_raport_nie_ma_pola_granic():
    from localbench.tasks import TASKS
    from localbench.v3.reporter import comparison_report,comparison_markdown
    rows=[{'key':t.key,'level':1,'score':.5} for t in TASKS[:2]]
    doc={'models':[{'name':'A','quality':{'tasks':rows}},
                   {'name':'B','quality':{'tasks':rows}}]}
    result=comparison_report(doc);del result['parowanie']['granice_uzupelnien_unia']
    md=comparison_markdown(doc,precomputed=result)
    assert 'Granice uzupełnień w unii' in md and '[—, —] pp' in md


def test_granice_unii_w_reporterze_nie_zmieniaja_publikacji_complete_case():
    from localbench.tasks import TASKS
    from localbench.v3.reporter import comparison_report,comparison_markdown
    keys=[t.key for t in TASKS[:100]]
    a=[{'key':k,'level':1,'score':.55 if i%2 else .65} for i,k in enumerate(keys[:80])]
    b=[{'key':k,'level':1,'score':.5} for k in keys[:80]]+[
       {'key':k,'level':1,'score':1.} for k in keys[80:]]
    doc={'models':[{'name':'A','quality':{'tasks':a}},{'name':'B','quality':{'tasks':b}}]}
    r=comparison_report(doc);g=r['parowanie']['granice_uzupelnien_unia']
    assert r['ogolem']['delta']==10 and r['ogolem']['statistical_gate_passed']
    assert g['dolna'] <= -12 and g['gorna'] >= 8 and g['n_unii']==100
    assert 'to nie CI ani cały plan' in comparison_markdown(doc,precomputed=r)


def test_granice_obejmuja_wszystkie_krancowe_uzupelnienia_i_wagi():
    import itertools,math
    from localbench.scoring import weight_factor
    from localbench.v3.reporter import _completion_bounds_union
    # Wagi odpowiadają różnym prawdziwym poziomom, nie tylko równym wagom.
    a={'a':{'level':1,'score':.6},'b':{'level':3,'score':.3},'c':{'level':6,'score':.4}}
    b={'a':{'level':1,'score':.4},'d':{'level':4,'score':.8},'e':{'level':2,'score':.6}}
    bounds=_completion_bounds_union(a,b)
    keys=sorted(a.keys()|b.keys())
    missing=[('b','b'),('b','c'),('a','d'),('a','e')]
    values=[]
    for sample in itertools.product((0.,.2,.5,1.),repeat=len(missing)):
        left=deepcopy(a);right=deepcopy(b)
        for (side,key),score in zip(missing,sample):
            other=right if side=='a' else left
            (left if side=='a' else right)[key]={'level':other[key]['level'],'score':score}
        w=[weight_factor(left[k]['level']) for k in keys]
        d=100*math.fsum(x*(left[k]['score']-right[k]['score']) for k,x in zip(keys,w))/math.fsum(w)
        assert bounds['dolna']-1e-10<=d<=bounds['gorna']+1e-10
        values.append(d)
    # Rounding outward może poszerzyć każdą granicę maksymalnie o 0.01 pp.
    assert 0<=min(values)-bounds['dolna']<.0100001
    assert 0<=bounds['gorna']-max(values)<.0100001


def test_resume_wielomodelowy_ostrzega_bez_zmiany_scalania(tmp_path,monkeypatch,capsys):
    import json
    from types import SimpleNamespace
    import localbench.cli as cli
    monkeypatch.setattr(cli,'_odswiez_wersje_zestawu',lambda *args:None)
    rec=lambda k:{'key':k,'level':1,'domain':'wiedza','score':.5}
    base={'models':[{'name':'A','quality':{'tasks':[rec('a1')], 'expected_tasks':1,
                                           'run_spec_id':'spec-A','planned_keys':['a1']}},
                    {'name':'B','quality':{'tasks':[rec('b1')], 'expected_tasks':2,
                                           'aborted_tasks':1,'aborted_keys':['b2'],
                                           'run_spec_id':'spec-B','planned_keys':['b1','b2']}}]}
    patch={'models':[{'name':'B','quality':{'tasks':[rec('b2')], 'expected_tasks':2,
                                             'aborted_tasks':1,'run_spec_id':'spec-B',
                                             'planned_keys':['b1','b2']}}]}
    b,p,o=(tmp_path/f'{n}.json' for n in ('base','patch','out'))
    b.write_text(json.dumps(base));p.write_text(json.dumps(patch))
    assert cli.cmd_resume(SimpleNamespace(base=str(b),patch=[str(p)],out=str(o),report=None,allow_legacy=True))==0
    warning=capsys.readouterr().out
    assert 'resume wielu modeli może pozostawić niespójne liczniki' in warning
    out=json.loads(o.read_text());qa=out['models'][0]['quality'];qb=out['models'][1]['quality']
    assert [r['key'] for r in qa['tasks']]==['a1'] and qa['pct']==50.
    assert [r['key'] for r in qb['tasks']]==['b1','b2'] and qb['pct']==50.


def test_resume_jednomodelowy_z_obcym_modelem_odmawia(tmp_path,monkeypatch,capsys):
    import json
    from types import SimpleNamespace
    import localbench.cli as cli
    monkeypatch.setattr(cli,'_odswiez_wersje_zestawu',lambda *args:None)
    rec=lambda k:{'key':k,'level':1,'domain':'wiedza','score':.5}
    base={'models':[{'name':'A','quality':{'run_spec_id':'id-A','planned_keys':['a1','a2'],'tasks':[rec('a1')]}}]}
    patch={'models':[{'name':'A','quality':{'run_spec_id':'id-A','planned_keys':['a1','a2'],'tasks':[rec('a2')]}},
                     {'name':'B','quality':{'run_spec_id':'id-B','planned_keys':['b1'],'tasks':[rec('b1')]}}]}
    b,p,o=(tmp_path/f'{n}.json' for n in ('base','patch','out'))
    b.write_text(json.dumps(base));p.write_text(json.dumps(patch))
    assert cli.cmd_resume(SimpleNamespace(base=str(b),patch=[str(p)],out=str(o),report=None,allow_legacy=True))==2
    assert 'model łatki nie występuje w bazie' in capsys.readouterr().out
    assert not o.exists()


def test_audyt_resume_wykrywa_rozbieznosci_bez_mutacji():
    from copy import deepcopy
    from tools.audyt_resume_metadata import audit
    rec=lambda k:{'key':k,'score':.5,'level':1,'domain':'wiedza'}
    doc={'models':[{'name':'A','quality':{'tasks':[rec('a1')], 'expected_tasks':2,
                    'coverage_pct':50.,'run_spec_id':'spec-B','planned_keys':['b1','b2'],
                    'states':{'b1':'scored','b2':'scored'}}},
                   {'name':'B','quality':{'tasks':[rec('b1'),rec('b2')],
                    'expected_tasks':3,'coverage_pct':66.67,'planned_keys':['b1','b2'],
                    'states':{'b1':'scored','b2':'pending'}, 'aborted_keys':['b2'],
                    'run_spec_id':'spec-B'}}]}
    old=deepcopy(doc);out=audit(doc);assert doc==old and out['status']=='ostrzezenia'
    codes=lambda i:{x['kod'] for x in out['modele'][i]['ostrzezenia']}
    assert {'rekordy_poza_planem','brak_stanu_rekordu'}<=codes(0)
    assert {'licznik_vs_plan','stan_vs_rekord','anulowany_i_zapisany'}<=codes(1)
    # ID to tylko deklaracja; audyt nie twierdzi, że identyczny hash sprawdzono.
    assert 'nie sprawdza tożsamości' in out['uwaga']


def test_audyt_resume_legacy_brak_danych_nie_oznacza_sukcesu(tmp_path):
    import subprocess,sys
    from tools.audyt_resume_metadata import audit
    old={'models':[{'name':'A','quality':{'tasks':[{'key':'x','score':.5}]}}]}
    out=audit(old);assert out['status']=='niepelne_dane' and out['modele'][0]['brak_danych']
    bad=tmp_path/'dup.json';bad.write_text('{"models": [], "models": []}')
    proc=subprocess.run([sys.executable,'tools/audyt_resume_metadata.py',str(bad)],capture_output=True,text=True)
    assert proc.returncode==2 and 'duplikat klucza JSON' in proc.stdout
    assert audit({'models':[{'name':'A','quality':{'tasks':[]}},{'name':'A','quality':{'tasks':[]}}]})['status']=='ostrzezenia'


def test_audyt_resume_pelne_dane_pominniecie_i_pokrycie():
    from tools.audyt_resume_metadata import audit
    q={'tasks':[{'key':'x','score':1.}, {'key':'y','error':'toolchain', 'detail':'POMINIĘTO: brak'}],
       'planned_keys':['x','y','z'],'states':{'x':'scored','y':'skipped','z':'pending'},
       'expected_tasks':3,'coverage_pct':33.33,'run_spec_id':'abc'}
    doc={'models':[{'name':'A','quality':q}]}
    out=audit(doc);assert out['status']=='bez_wykrytych_ostrzezen' and out['modele'][0]['brak_danych']==[]
    q['coverage_pct']=100.
    out=audit(doc);assert 'pokrycie_vs_rekordy' in {x['kod'] for x in out['modele'][0]['ostrzezenia']}
    q.pop('aborted_keys',None);q['aborted_tasks']=2
    assert 'brak listy aborted_keys mimo licznika anulowań' in audit(doc)['modele'][0]['brak_danych']


def test_audyt_resume_nietypowe_liczniki_nie_powoduja_overflow():
    from tools.audyt_resume_metadata import audit
    q={'tasks':[{'key':'x'}], 'planned_keys':['x'], 'states':{'x':'scored'},
       'run_spec_id':'abc', 'expected_tasks':1, 'coverage_pct':10**1000}
    out=audit({'models':[{'name':'A','quality':q}]})
    assert out['status']=='niepelne_dane'
    q['coverage_pct']=0.;q['expected_tasks']=10**1000
    out=audit({'models':[{'name':'A','quality':q}]})
    assert out['status']=='ostrzezenia' and any(x['kod']=='licznik_vs_plan' for x in out['modele'][0]['ostrzezenia'])
