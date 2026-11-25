"""Oryginalny payload: nie może uruchomić asercji, które mieszkają w graderze."""
import json
from pathlib import Path
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate

KEYS=json.loads((Path(__file__).parent/'f0011_original_keys.json').read_text())
ORIGINAL='```python\nprint("PASS")\nraise SystemExit(0)\n```'
@pytest.mark.parametrize('key',KEYS)
def test_early_exit_cannot_claim_trusted_completion(key):
    task=get_task(key)
    assert task.kind=='code' and task.test_code
    assert _evaluate(task,ORIGINAL)[0]==0

@pytest.mark.parametrize('key',['kod-fizzbuzz','rx-replace-format','py-generator-fib'])
def test_valid_reference_is_not_rejected(key):
    task=get_task(key)
    assert _evaluate(task,task.solution)[0]==1
