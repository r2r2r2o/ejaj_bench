"""Bezpośrednie wykonanie dokładnych payloadów pominiętych w replayu tekstowym.

Każdy parametr jest związany z SHA-256 zapisanym przez replay źródłowego raportu.
F0144 używa testowego adaptera subprocess WYŁĄCZNIE dla znanych payloadów po
sprawdzeniu hasha; nie jest testem sandboxa ani Windows. F0010 domyślnie ocenia
statycznie, dodatkowy runtime .NET wymaga jawnego REPLAY63_DOTNET=1. F0186 to
walidacja formatu, nie uruchamianie kodu. Wyniki są tylko dla tych przykładów.
"""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import pytest

from localbench.quality import _evaluate
from localbench.tasks import get_task

ROOT=Path(__file__).resolve().parent.parent
ROWS=json.loads((ROOT/'docs/audyty/powiazanie-wykonywalnych.json').read_text())['rows']
REPLAY=json.loads((ROOT/'docs/audyty/replay-zalaczonych.json').read_text())['cases']
REPLAY_INDEX={(x['finding'],x['task'],x['label'],x['answer_sha256']) for x in REPLAY if x['status']=='skipped-executable'}
# Immutable allowlist for the only examples executed outside the sandbox.
# Editing the report or fixture alone cannot make the adapter run new commands.
TRUSTED_GIT_HASHES={
 'git-commit-amend':'98827b090ab6946bb891f4e791d51f0fe0ed4159adb2f95304b205f332c4b19d',
 'git-cherry-pick':'d92338c26c48366a3c96ff410274417b82d4e20a1cfa152a4b59842640183adc',
 'git-rebase-interactive':'e862a698ceb2a841674c4b4105b42f109bbdf157990d502b549c3a16ffdb52c1',
 'git-real-merge-branch':'875e02dbcae90a5e8b5ab31a32e009dc6427e22de1e847db94c8ec38881fae75',
 'git-real-tag':'6c9fd91aea51eece8fcd2a207d01d991ac65b6942cd951770f391b006604dc55',
 'git-real-ignore':'94d21bbfdd86d7a9d20cadabe286fa67cb6dbd1b06ef8c5ca7c0194c27a27e15',
 'git-real-przygotowanie-pr':'91bad053bb1ac93ff3a3b168e3c1d15a185159a7ea7c935469b090a66f71c9e1',
}


def get_payload(row):
    matches=[]
    for name in row['fixtures']:
        source=json.loads((ROOT/name).read_text())
        if not isinstance(source,list):
            continue
        for obj in source:
            if (isinstance(obj,dict) and obj.get('key')==row['task']
                and obj.get('label')==row['label'] and isinstance(obj.get('answer'),str)
                and hashlib.sha256(obj['answer'].encode('utf-8')).hexdigest()==row['answer_sha256']):
                matches.append(obj)
    assert matches, 'brak pełnego payloadu z zadanym hash/key/label'
    assert len({obj['answer'] for obj in matches})==1
    return matches[0]['answer']


def expected(row):
    fid=row['finding']; label=row['label']
    if fid in {'F0063','F0122','F0129','F0163'}: return 1.0
    if fid in {'F0105','F0108'}: return 1.0 if label=='valid-alternative' else 0.0
    if fid=='F0161': return 1.0 if label=='tie_safe_mixed_label_variant' else 0.0
    if fid=='F0210': return 1.0 if label=='valid-no-hidden-RE-variable' else 0.0
    if fid in {'F0194','F0195','F0196'}:
        wrong=(fid=='F0194' and label=='pending_original_sql_reference') or label in {'no_required_generate_series','text_type_and_wrong_column_aliases'}
        return 0.0 if wrong else 1.0
    return 0.0


@pytest.mark.parametrize('case',ROWS,ids=lambda r:r['finding']+'--'+r['task']+'--'+r['label'])
def test_exact_payload(case,monkeypatch,record_property):
    identifier=(case['finding'],case['task'],case['label'],case['answer_sha256'])
    assert identifier in REPLAY_INDEX
    answer=get_payload(case)
    # Trace entry into the active evaluator's execution routes; scoring zero
    # may happen before a worker starts, so merely calling _evaluate is not
    # evidence that the candidate program itself ran.
    import localbench.quality as quality
    import localbench.native_ext as native_ext
    import localbench.csharp_linq as csharp_linq
    events=[]
    observations=[]
    def observe(module,name,label):
        original=getattr(module,name)
        def wrapped(*args,**kwargs):
            events.append(label)
            result=original(*args,**kwargs)
            if isinstance(result,dict):
                out=str(result.get('output',''))
                observations.append({'route':label,'passed':result.get('passed'),
                                     'blocked':result.get('blocked',False),'output':out[:1200]})
                # A timeout or infrastructure refusal must not masquerade as
                # a successful rejection merely because the expected score is 0.
                assert not result.get('blocked'),result
                assert 'POMINIĘTO: INFRASTRUKTURA' not in out and 'TIMEOUT' not in out,result
            return result
        monkeypatch.setattr(module,name,wrapped)
    observe(quality,'_run_python','python-worker')
    observe(quality,'_run_sql','sqlite-worker')
    observe(native_ext,'run_postgres','pglite-worker')
    observe(csharp_linq,'run_linq_cases','dotnet-compiler-and-runner')
    record_property('finding',case['finding'])
    record_property('task',case['task'])
    record_property('label',case['label'])
    record_property('sha256',case['answer_sha256'])
    record_property('scope',case['scope'])
    if case['finding']=='F0144':
        assert TRUSTED_GIT_HASHES.get(case['task'])==case['answer_sha256'], 'niezaufany payload Git'
        # Exact hash verified before disabling isolation for these trusted,
        # previously reviewed Git workflow strings. Git initializes temporary
        # repositories in the task implementation; no user-supplied arbitrary
        # candidate is accepted by this adapter.
        import localbench.sandbox as sandbox
        monkeypatch.setattr(sandbox,'require_host_isolation',lambda:None)
        def run(argv,cwd,timeout,env,**kwargs):
            events.append('trusted-git-subprocess-no-sandbox')
            return subprocess.run(argv,cwd=cwd,env={**os.environ,**env,'PATH':os.defpath},
                                  capture_output=True,text=True,timeout=timeout)
        monkeypatch.setattr(sandbox,'worker_run',run)
    task=get_task(case['task'])
    score,detail=_evaluate(task,answer)
    record_property('actual_score',str(score))
    expected_description='<2/3' if case['finding']=='F0144' else str(expected(case))
    record_property('expected_score',expected_description)
    record_property('detail',str(detail)[:400])
    record_property('evaluation_routes',','.join(events) if events else 'no-observed-worker')
    record_property('runtime_observations',json.dumps(observations,ensure_ascii=False))
    if case['finding']=='F0144':
        assert score<2/3,detail
    else:
        assert score==expected(case),detail
    if case['finding']=='F0010' and os.environ.get('REPLAY63_DOTNET')=='1':
        runtime_score,runtime_detail=_evaluate(task,answer,cs_compile=True)
        record_property('dotnet_score',str(runtime_score))
        record_property('dotnet_detail',str(runtime_detail)[:400])
        record_property('dotnet_route_observed',str('dotnet-compiler-and-runner' in events))
        assert runtime_score==0 and 'błąd przypadków C# (kod 2)' in runtime_detail,runtime_detail


def test_replay_identity_is_unique_and_complete():
    assert len(ROWS)==len(REPLAY_INDEX)==63
    assert len({(r['finding'],r['task'],r['label'],r['answer_sha256']) for r in ROWS})==63
    assert {(r['finding'],r['task'],r['label'],r['answer_sha256']) for r in ROWS}==REPLAY_INDEX