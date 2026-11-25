"""Dodatkowe świadki: payloady zatrzymane przez statyczne kontrole replayu.

Wywołania TYLKO na 8 stałych payloadach po weryfikacji SHA. Test świadomie
pomija konkretny strażnik aktywnego gradera w celu obserwacji pracy workera;
wynik NIE jest oceną zadania. Python i SQLite uruchamiane przez istniejący
izolowany worker. Nie uruchamia JSON-a ani Git poza sandboxem.
"""
import pytest
from localbench.quality import _run_python, _run_sql
from localbench.tasks import get_task
from localbench.util import extract_all_codes, extract_code
from localbench._sql_extract import extract_sql
from replay_fixtures import REPLAY_ROWS, exact_payload

KEYS={
 ('F0013','u-top-sql-mediana'), ('F0035','debug-kolejka'), ('F0054','logika-bitowe'),
 ('F0128','kod-statystyki'), ('F0128','edge-druga-najwieksza'), ('F0128','edge-float-sum'),
 ('F0162','u-top-python-suma-cyfr'), ('F0250','ds-topk-kod'),
}
CASES=[r for r in REPLAY_ROWS if (r['finding'],r['task']) in KEYS]


@pytest.mark.parametrize('case',CASES,ids=lambda r:r['finding']+'--'+r['task']+'--'+r['label'])
def test_observe_worker_after_precheck_bypass(case,record_property):
    answer=exact_payload(case); task=get_task(case['task'])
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
