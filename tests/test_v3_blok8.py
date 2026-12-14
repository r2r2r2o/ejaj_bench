"""Regresje i rozpoznanie ograniczeń implementacji v3 — blok 8."""
from __future__ import annotations


def test_b60_dokladna_dziesietna_granica_bez_stalego_epsilonu():
    import json
    from localbench.v3.spec import TaskSpec, VerifierKind
    from localbench.v3.verifiers import StructuredVerifier
    spec = TaskSpec(key='k', domain='d', level=1, prompt='p', verifier_kind=VerifierKind.STRUCTURED,
                    answer_schema={'typ':'number'}, numeric_expected=0.3, numeric_tolerance=0.1)
    v = StructuredVerifier()
    for value in ('0.2', '0.4', '0.399999999999999999999', '0.200000000000000000001'):
        assert v.verify(spec, '{"wynik":'+value+'}').score == 1, value
    for value in ('0.199999999999999999999', '0.400000000000000000001', '0.4000000005'):
        assert v.verify(spec, '{"wynik":'+value+'}').score == 0, value
    assert v.verify(spec, json.dumps({'wynik':'0,4'})).score == 1
    for value in ('true', 'NaN', 'Infinity', 'null', '1e1001'):
        result = v.verify(spec, '{"wynik":'+value+'}')
        assert result.score == 0 and not result.infra, value


def test_b60_wszystkie_52_wartosci_wewnatrz_na_granicy_i_poza():
    import json
    from decimal import Decimal
    from localbench.tasks import TASKS
    from localbench.v3.spec import TaskSpec, VerifierKind
    from localbench.v3.verifiers import StructuredVerifier
    specs = [s for t in TASKS if (s:=TaskSpec.from_task(t)).verifier_kind == VerifierKind.STRUCTURED]
    assert len(specs) == 52
    v = StructuredVerifier()
    for s in specs:
        target=Decimal(str(s.numeric_expected)); tol=Decimal(str(s.numeric_tolerance))
        for value in (target, target+tol, target-tol):
            assert v.verify(s,json.dumps({'wynik':str(value)})).score == 1, (s.key,value)
        for value in (target+tol+Decimal('0.0000000005'), target-tol-Decimal('0.0000000005')):
            assert v.verify(s,json.dumps({'wynik':str(value)})).score == 0, (s.key,value)


def test_b52_runtime_type_hints_and_all_import_orders():
    import subprocess
    import sys
    code = '''
{imports}
from typing import get_type_hints
from localbench.v3.spec import TaskSpec, Verifier, Verdict, MutationSuite, DifficultySource, Reporter
from localbench.v3.classification import VerifierKind
from localbench.v3 import protocols
assert Verifier is protocols.Verifier and Verdict is protocols.Verdict
assert get_type_hints(Verifier)['kind'] is VerifierKind
for method in (Verifier.verify, MutationSuite.cases, MutationSuite.check):
    assert get_type_hints(method)['spec'] is TaskSpec
ns = {{}}
exec('from localbench.v3.spec import *', ns)
assert ns['Verifier'] is Verifier and ns['TaskSpec'] is TaskSpec
'''
    for order in ('import localbench.v3.protocols; import localbench.v3.spec',
                  'import localbench.v3.spec; import localbench.v3.protocols',
                  'import localbench.tasks; import localbench.v3.protocols',
                  'import localbench.quality; import localbench.v3.protocols'):
        p=subprocess.run([sys.executable,'-c',code.format(imports=order)],
                         text=True,capture_output=True,timeout=30)
        assert p.returncode == 0, p.stderr


def test_b59_centralny_scorer_b_stosuje_kontrakt_odpowiedzi_tekstowej():
    from localbench import quality
    from localbench.tasks import TASKS
    from localbench.v3.spec import TaskSpec, VerifierKind
    from localbench.v3.quality_bridge import evaluate_response_b
    from localbench.v3.verifiers import StructuredVerifier
    specs = [(t,s) for t in TASKS
             if (s:=TaskSpec.from_task(t)).verifier_kind == VerifierKind.STRUCTURED]
    assert len(specs) == 52
    for task, spec in specs:
        for text in (str(spec.numeric_expected), 'Nie wiem.', '', '999999999'):
            assert evaluate_response_b(task, text) == quality._evaluate(task, text, cs_compile=False), (task.key,text)
    task, spec = next((t,s) for t,s in specs if s.key == 'mat-ciag-aritmetyczny')
    assert evaluate_response_b(task, '19')[0] == 1
    assert evaluate_response_b(task, 'a6 = 19; a5 = 15.')[0] == 0
    assert StructuredVerifier().verify(spec, '{"wynik":19}').score == 1


def test_centralny_scorer_b_przekazuje_cs_compile_wynik_detale_i_wyjatki(monkeypatch):
    from localbench import quality
    from localbench.tasks import get_task
    from localbench.client import LLMError
    from localbench.v3.quality_bridge import evaluate_response_b
    import pytest
    task=get_task('wiedza-stolice'); calls=[]
    def fake(t, answer, cs_compile=False):
        calls.append((t,answer,cs_compile))
        if answer == 'infra': raise LLMError('INFRASTRUKTURA: test')
        return .73723, 'pełny detail ' + 'x'*300
    monkeypatch.setattr(quality,'_evaluate',fake)
    out=evaluate_response_b(task,'free B',cs_compile=True)
    assert out == (.73723, 'pełny detail ' + 'x'*300)
    assert calls == [(task,'free B',True)]
    with pytest.raises(LLMError,match='INFRASTRUKTURA'):
        evaluate_response_b(task,'infra',cs_compile=False)
    assert len(calls) == 2


def test_produkcja_b_wybiera_piec_centralnych_verifierow_i_nie_zmienia_score(monkeypatch):
    from types import SimpleNamespace
    from localbench import quality
    from localbench.client import LLMError
    from localbench.config import ModelConfig, Settings
    from localbench.tasks import get_task
    from localbench.v3.layer import V3RunPolicy
    from localbench.v3.verifiers import _ResponseBViaLegacy
    from localbench.v3.spec import TaskSpec
    keys=['mat-ciag-aritmetyczny','wnios-klamca-paradoks','wiedza-stolice',
          'wiedza-v-daty','kod-fizzbuzz']
    routes=[]; calls=[]
    original = _ResponseBViaLegacy.evaluate_response_b
    def watch(self,spec,answer):
        routes.append((spec.verifier_kind,type(self).__name__,answer))
        return original(self,spec,answer)
    monkeypatch.setattr(_ResponseBViaLegacy,'evaluate_response_b',watch)
    monkeypatch.setattr(V3RunPolicy,'run',lambda self,*a,**kw: {'self_grade_pct': 99, 'v3_enabled': True})
    def legacy(task,answer,cs_compile=False):
        calls.append((task.key,answer,cs_compile))
        return .73256, 'kompletny szczegół'
    monkeypatch.setattr(quality,'_evaluate',legacy)
    class Client:
        def reset_context(self):return {}
        def chat(self,*args,**kwargs):
            return SimpleNamespace(text='odpowiedź B',out_tokens=1,usage={},prompt_tokens=2,
                                   decode_tps=1.,prefill_tps=1.,ttft_s=.1,wall_s=.2,
                                   finish_reason='stop',reasoning='')
    monkeypatch.setenv('LOCALBENCH_V3','1')
    for key in keys:
        result=quality._run_one_task(Client(),ModelConfig(name='x'),Settings(),get_task(key),
                                     cs_compile=True,max_tokens_cap=0)
        assert result['score']==.733 and result['detail']=='kompletny szczegół'
    assert len(routes)==5 and len({r[0] for r in routes})==5
    assert all(r[2]=='odpowiedź B' for r in routes)
    assert len(calls)==5 and all(c[2] is True for c in calls)
    monkeypatch.setenv('LOCALBENCH_V3','0')
    result=quality._run_one_task(Client(),ModelConfig(name='x'),Settings(),get_task(keys[0]),
                                 cs_compile=False,max_tokens_cap=0)
    assert result['score']==.733 and len(routes)==5 and len(calls)==6


def test_produkcja_b_infra_nie_zamienia_sie_w_zero_modelu(monkeypatch):
    from types import SimpleNamespace
    from localbench import quality
    from localbench.client import LLMError
    from localbench.config import ModelConfig, Settings
    from localbench.tasks import get_task
    from localbench.v3.layer import V3RunPolicy
    monkeypatch.setenv('LOCALBENCH_V3','1')
    monkeypatch.setattr(V3RunPolicy,'run',lambda self,*a,**kw: {})
    def legacy(*a,**kw):raise LLMError('INFRASTRUKTURA: brak zależności')
    monkeypatch.setattr(quality,'_evaluate',legacy)
    class Client:
        def reset_context(self):return {}
        def chat(self,*a,**kw):return SimpleNamespace(text='x',out_tokens=1,usage={},prompt_tokens=2,
            decode_tps=1.,prefill_tps=1.,ttft_s=.1,wall_s=.2,finish_reason='stop',reasoning='')
    r=quality._run_one_task(Client(),ModelConfig(name='x'),Settings(),get_task('wiedza-stolice'),
                            cs_compile=False,max_tokens_cap=0)
    assert r['error'] is True and r['_infra']=='toolchain' and 'brak zależności' in r['detail']


def test_a39_stan_z_danych_nie_z_biezacego_srodowiska(monkeypatch):
    from localbench.v3.reporter import comparison_report, comparison_markdown
    rows=[{'key':'wiedza-stolice','level':1,'score':.7},
          {'key':'mat-suma-gaussa','level':2,'score':.3}]
    a={'name':'A','quality':{'tasks':rows,'v3': {'protocol':'two-channel-default','two_channel_enabled':True}}}
    b={'name':'B','quality':{'tasks':rows}}
    doc={'models':[a,b]}
    monkeypatch.setenv('LOCALBENCH_V3','0')
    x=comparison_report(doc)
    assert x['protokol_w_danych']=={'A':'two-channel-default','B':'nieznany'}
    assert x['konfiguracja_renderera']['protocol']=='legacy-single-channel'
    text=comparison_markdown(doc,precomputed=x)
    assert 'Protokół zapisany w danych' in text and '`nieznany`' in text
    assert 'Metoda tego porównania' in text
    assert 'nie niezależny dowód' in text and 'bieżącego rejestru' in text
    monkeypatch.setenv('LOCALBENCH_V3','1')
    y=comparison_report(doc)
    assert y['protokol_w_danych']==x['protokol_w_danych']
    assert y['konfiguracja_renderera']['protocol']=='two-channel-default'
    b['quality']['v3']={'protocol':'two-channel-default','two_channel_enabled':False}
    assert comparison_report(doc)['protokol_w_danych']['B']=='sprzeczne_metadane'


def test_produkcyjne_b_rzeczywisty_oceniacz_jeden_raz_z_sandboxem(monkeypatch):
    """Nie uruchamia modeli: 4 wybrane rzeczywiste ewaluatory, trace jednego B."""
    from types import SimpleNamespace
    from localbench import quality
    from localbench.client import LLMError
    from localbench.config import ModelConfig, Settings
    from localbench.tasks import get_task
    from localbench.v3.layer import V3RunPolicy
    from localbench.v3.spec import TaskSpec
    monkeypatch.setenv('LOCALBENCH_V3','1')
    monkeypatch.setattr(V3RunPolicy,'run',lambda self,*a,**kw: {})
    original = quality._evaluate
    calls=[]
    def traced(task,answer,cs_compile=False):
        try:
            result=original(task,answer,cs_compile=cs_compile)
        except LLMError as exc:
            calls.append(('error',task.key,str(exc)));raise
        calls.append(('value',task.key,result));return result
    monkeypatch.setattr(quality,'_evaluate',traced)
    class Client:
        def __init__(self,text): self.text=text
        def reset_context(self):return {}
        def chat(self,*a,**kw):return SimpleNamespace(text=self.text,out_tokens=1,usage={},prompt_tokens=2,
            decode_tps=1.,prefill_tps=1.,ttft_s=.1,wall_s=.2,finish_reason='stop',reasoning='')
    for key in ('kod-fizzbuzz','u-top-sql-mediana','bash-logi-bledow','cs-linq'):
        task=get_task(key);before=len(calls);answer=TaskSpec.from_task(task).reference_solution
        result=quality._run_one_task(Client(answer),ModelConfig(name='x'),Settings(),task,
                                     cs_compile=False,max_tokens_cap=0)
        assert len(calls)==before+1 and calls[-1][1]==key
        if calls[-1][0]=='error':
            assert result['error'] and result['_infra']=='toolchain'
        else:
            score,detail=calls[-1][2]
            assert result['score']==round(float(score),3) and result['detail']==detail


def test_execution_requirement_odrebny_od_typu_verifiera_i_rownosc_starej_bramki():
    from types import SimpleNamespace
    from localbench.tasks import TASKS
    from localbench.v3.execution import EXECUTION_KINDS,execution_requirement,requires_execution
    from localbench.v3.spec import TaskSpec
    for task in TASKS:
        spec=TaskSpec.from_task(task)
        assert spec.execution_requirement==execution_requirement(task)
        for cs_compile in (False,True):
            before=((task.kind in EXECUTION_KINDS and not (task.kind=='cs' and not cs_compile))
                    or bool(getattr(task.evaluator,'requires_exec',False)))
            assert requires_execution(task,cs_compile=cs_compile)==before,task.key
    text_task=next(t for t in TASKS if t.key=='bash-logi-bledow')
    spec=TaskSpec.from_task(text_task)
    assert spec.verifier_kind.value=='consistency' and spec.execution_requirement=='always'
    dynamic=SimpleNamespace(kind='cs',evaluator=None)
    assert execution_requirement(dynamic)=='if_cs_compile'
    assert not requires_execution(dynamic,cs_compile=False)
    assert requires_execution(dynamic,cs_compile=True)
    dynamic.evaluator=SimpleNamespace(requires_exec=True)
    assert requires_execution(dynamic,cs_compile=False)  # brama czyta zywy obiekt


def test_syntetyczny_e2e_v3_dwa_modele_zapisany_protokol(monkeypatch,tmp_path):
    """Prawdziwy pipeline quality/RunSpec/report, fikcyjny klient bez modelu."""
    import json
    from types import SimpleNamespace
    from localbench import quality
    from localbench.config import ModelConfig, Settings
    from localbench.v3.reporter import comparison_report
    monkeypatch.setenv('LOCALBENCH_V3','1')
    class Fake:
        def __init__(self):self.calls=0
        def reset_context(self):return {'slots_total':1,'slots_erased':1,'slots_erase_confirmed':True}
        def chat(self,model,messages,**kwargs):
            self.calls+=1
            marker=messages[0]['content']
            if marker.startswith('LOCALBENCH_V3_CHANNEL_A'):
                data={'wynik':19,'pewnosc':.9} if '"type": "number"' in messages[1]['content'] else {'wynik':'Canberra','pewnosc':.9}
                text=json.dumps(data)
            elif marker.startswith('LOCALBENCH_V3_SELF_GRADE'):
                text='{"ocena_1":90,"ocena_2":80,"ocena_3":10}'
            else:
                text='Australia: Canberra\nKanada: Ottawa\nBrazylia: Brasília\nIndie: New Delhi\nWynik: 19'
            return SimpleNamespace(text=text,out_tokens=5,usage={},prompt_tokens=5,decode_tps=1.,
                                   prefill_tps=1.,ttft_s=.1,wall_s=.2,finish_reason='stop',reasoning='')
    keys=['wiedza-stolice','mat-ciag-aritmetyczny'];models=[]
    for name in ('A','B'):
        client=Fake()
        q=quality.run_quality(client,ModelConfig(name=name),Settings(max_tokens_quality=64),
                              keys=keys,progress=False,shuffle=False,runspec_dir=str(tmp_path/name))
        assert client.calls==3*len(keys)
        assert all(t['v3_enabled'] and t['capability_group'] for t in q['tasks'])
        models.append({'name':name,'quality':q})
    a,b=(m['quality']['run_spec_ref'] for m in models)
    assert a['run_spec_id']!=b['run_spec_id']
    report=comparison_report({'models':models})
    assert report['protokol_w_danych']=={'A':'two-channel-default','B':'two-channel-default'}
    assert all(not g['publishable'] for g in report['grupy'])  # n<60


def test_all_requires_exec_text_fail_closed_when_sandbox_blocked(monkeypatch):
    from localbench.tasks import TASKS
    from localbench import quality, sandbox
    from localbench.client import LLMError
    import pytest
    tasks=[t for t in TASKS if t.kind=='text' and getattr(t.evaluator,'requires_exec',False)]
    assert len(tasks)==30
    monkeypatch.setattr(sandbox,'require_host_isolation',lambda:{'output':'test izolacji'})
    from localbench.v3.quality_bridge import evaluate_response_b
    for t in tasks:
        with pytest.raises(LLMError,match='INFRASTRUKTURA'):
            evaluate_response_b(t,'nie uruchamiaj')



def test_proweniencja_nie_zmienia_rankingu_delta_ani_grup():
    from copy import deepcopy
    from localbench.tasks import TASKS
    from localbench.v3.classification import capability_group
    from localbench.v3.reporter import comparison_report
    keys=[t.key for t in TASKS if capability_group(t.domain)=='logika_rozumowanie'][:80]
    def model(name,base):
        return {'name':name, 'quality':{'tasks':[{'key':k,'level':1,'score':base+(.1 if i%2 and name=='A' else 0)} for i,k in enumerate(keys)]}}
    data={'models':[model('A',.7),model('B',.1)]}
    old=comparison_report(data)
    varied=deepcopy(data)
    varied['models'][0]['quality']['v3']={'protocol':'two-channel-default','two_channel_enabled':True}
    varied['models'][1]['quality']['v3']={'protocol':'legacy-single-channel','two_channel_enabled':False}
    for m in varied['models']:
        for row in m['quality']['tasks']: row['capability_group']='bazy_orm'
    new=comparison_report(varied)
    assert old['ogolem']==new['ogolem']
    # B63 (2026-11-30): zapisana deklaracja rekordu ma pierwszeństwo przed
    # bieżącym rejestrem — zmienia się TYLKO etykieta grupy, nie liczby,
    # bramki ani ranking/Δ.
    assert {g['grupa'] for g in new['grupy']}=={'bazy_orm'}
    assert {g['grupa'] for g in old['grupy']}=={'logika_rozumowanie'}
    for x, y in zip(old['grupy'], new['grupy']):
        mapa = dict(x); mapa['grupa'] = y['grupa']
        assert mapa == y, 'tylko etykieta grupy może się zmienić'
    assert new['grupy_pochodzenie']['deklaracja']==80
    assert new['grupy_pochodzenie']['rejestr']==0
    assert 'zapisanych rekordów' in new['ostrzezenie_pochodzenia_grup']
    assert old['ogolem']['statistical_gate_passed'] and old['grupy'][0]['statistical_gate_passed']
    assert new['grupy'][0]['statistical_gate_passed'] and not new['grupy'][0]['publishable']
    assert new['protokol_w_danych']=={'A':'two-channel-default','B':'legacy-single-channel'}


def test_taskspec_nowe_pole_nie_zmienia_dawnych_argumentow_pozycyjnych():
    from localbench.v3.spec import TaskSpec, VerifierKind
    spec=TaskSpec('k','d',1,'p',VerifierKind.STRUCTURED,{},True,'declared','historyczna-grupa')
    assert spec.capability_group=='historyczna-grupa'
    assert spec.execution_requirement=='unknown'


def test_samoocena_odrzuca_niejednoznaczny_json_bez_zmiany_score():
    from localbench.v3.self_grade import _parse_self_grade,run_self_grade
    from localbench.v3.spec import TaskSpec
    from localbench.tasks import get_task
    from localbench.scoring import summarize
    from types import SimpleNamespace
    import pytest
    valid='{"ocena_1":100,"ocena_2":60.5,"ocena_3":0}'
    assert _parse_self_grade(valid)=={'ocena_1':100.,'ocena_2':60.5,'ocena_3':0.}
    for invalid in ('{"ocena_1":0,"ocena_1":100,"ocena_2":0,"ocena_3":0}',
                    '{"ocena_1":"100","ocena_2":0,"ocena_3":0}',
                    '{"ocena_1":true,"ocena_2":0,"ocena_3":0}',
                    '{"ocena_1":NaN,"ocena_2":0,"ocena_3":0}',
                    '{"ocena_1":101,"ocena_2":0,"ocena_3":0}',
                    '{"ocena_1":100,"ocena_2":0}',
                    '{"ocena_1":100,"ocena_2":0,"ocena_3":0,"extra":1}',
                    'tekst '+valid, valid+' tekst'):
        with pytest.raises((ValueError,TypeError)):_parse_self_grade(invalid)
    class Client:
        def __init__(self):self.resets=0
        def reset_context(self):
            self.resets+=1
            return {'slots_erased':1,'slots_total':1,'slots_erase_confirmed':True}
        def chat(self,*args,**kwargs):
            return SimpleNamespace(text='{"ocena_1":0,"ocena_1":100,"ocena_2":0,"ocena_3":0}')
    c=Client()
    result=run_self_grade(c,SimpleNamespace(name='M'),SimpleNamespace(seed=3),
                          TaskSpec.from_task(get_task('wiedza-stolice')),'B')
    assert result.error and result.self_grade_pct is None and result.gate_ok is False
    assert c.resets==2 and result.context_cleared
    rec={'key':'k','domain':'x','level':1,'score':.75}
    a=summarize([rec]);b=summarize([{**rec,**result.as_record()}])
    for key in ('score','pct','max'):assert a[key]==b[key]
