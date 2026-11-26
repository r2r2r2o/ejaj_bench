"""test_2247_openapi_checks_the_exact_operation_and_response — wyodrębnione z tests/test_shard_recheck_correctness.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
import yaml

@pytest.mark.parametrize('misplaced', ['location', 'status', 'id', 'get_responses', 'location_schema'])
def test_openapi_checks_the_exact_operation_and_response(misplaced):
    task = get_task('rest-openapi')
    assert task is not None and task.solution
    payload = yaml.safe_load(task.solution)
    assert _evaluate(task, task.solution)[0] == 1.0
    tasks = payload['paths']['/tasks']
    detail = payload['paths']['/tasks/{id}']
    if misplaced == 'location':
        responses = tasks['post']['responses']
        responses['202'] = {'description': 'Pending', 'headers': responses['201'].pop('headers')}
    elif misplaced == 'status':
        payload['paths']['/other'] = {'get': {'parameters': tasks['get'].pop('parameters')}}
    elif misplaced == 'id':
        detail['patch']['parameters'][0]['in'] = 'query'
    elif misplaced == 'get_responses':
        del tasks['get']['responses']
    else:
        del tasks['post']['responses']['201']['headers']['Location']['schema']
    answer = '```yaml\n' + yaml.safe_dump(payload, sort_keys=False, allow_unicode=True) + '```'
    assert _evaluate(task, answer)[0] < PASS_THRESHOLD

