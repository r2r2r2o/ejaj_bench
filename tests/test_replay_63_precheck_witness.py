"""Dodatkowe świadki: payloady zatrzymane przez statyczne kontrole replayu.

Wywołania TYLKO na 8 stałych payloadach po weryfikacji SHA. Test świadomie
pomija konkretny strażnik aktywnego gradera w celu obserwacji pracy workera;
wynik NIE jest oceną zadania. Python i SQLite uruchamiane przez istniejący
izolowany worker. Nie uruchamia JSON-a ani Git poza sandboxem.
"""
import hashlib
import json
from pathlib import Path
import pytest
from localbench.quality import _run_python, _run_sql
from localbench.tasks import get_task
from localbench.util import extract_all_codes, extract_code
from localbench._sql_extract import extract_sql

ROOT=Path(__file__).resolve().parent.parent
ROWS=json.loads((ROOT/'docs/audyty/powiazanie-wykonywalnych.json').read_text())['rows']
KEYS={
 ('F0013','u-top-sql-mediana'), ('F0035','debug-kolejka'), ('F0054','logika-bitowe'),
 ('F0128','kod-statystyki'), ('F0128','edge-druga-najwieksza'), ('F0128','edge-float-sum'),
 ('F0162','u-top-python-suma-cyfr'), ('F0250','ds-topk-kod'),
}
CASES=[r for r in ROWS if (r['finding'],r['task']) in KEYS]


def payload(row):
    for filename in row['fixtures']:
        source=json.loads((ROOT/filename).read_text())
        if isinstance(source,list):
            for obj in source:
                if (isinstance(obj,dict) and obj.get('key')==row['task'] and obj.get('label')==row['label']
                    and isinstance(obj.get('answer'),str)
                    and hashlib.sha256(obj['answer'].encode()).hexdigest()==row['answer_sha256']):
                    return obj['answer']
    raise AssertionError('fixture nie odpowiada hash/key/label')


@pytest.mark.parametrize('case',CASES,ids=lambda r:r['finding']+'--'+r['task']+'--'+r['label'])
def test_observe_worker_after_precheck_bypass(case,record_property):
    answer=payload(case); task=get_task(case['task'])
    record_property('finding',case['finding']);record_property('task',case['task'])
    record_property('label',case['label']);record_property('sha256',case['answer_sha256'])
    if task.kind=='code':
        blocks=extract_all_codes(answer)
        if not blocks:
            candidate=extract_code(answer)
            blocks=[candidate] if candidate.strip() else []
        assert len(blocks)==1
        result=_run_python(blocks[0],task.test_code,task.data_files)
        route='python-worker-direct-precheck-bypassed'
    else:
        assert task.kind=='sql'
        result=_run_sql(extract_sql(answer),task.sql_setup or '',task.sql_expected or [],
                        ordered=task.sql_ordered,required_columns=task.sql_required_columns)
        route='sqlite-worker-direct-precheck-bypassed'
    record_property('route',route)
    record_property('worker_passed',str(result.get('passed')))
    record_property('worker_output',str(result.get('output',''))[:800])
    assert isinstance(result.get('passed'),bool) and 'output' in result,result
    assert not result.get('blocked'),result
    assert 'POMINIĘTO: INFRASTRUKTURA' not in result.get('output',''),result
    assert 'TIMEOUT' not in result.get('output',''),result


def test_exactly_eight_prechecked_payloads():
    assert len(CASES)==len(KEYS)==8
    assert {(r['finding'],r['task']) for r in CASES}==KEYS
