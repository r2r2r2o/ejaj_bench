"""Regresje RPC rzeczywistego rejestru dla F0251/F0253."""
import json
from pathlib import Path
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate

cases = json.loads((Path(__file__).parent/'counterexamples_f0250_0253.json').read_text())
cases = [f for f in cases if f['id'] in ('F0251','F0253')]

@pytest.mark.parametrize('case',cases,ids=lambda x:x['label'])
def test_registry_rejects_counterexample_and_accepts_reference(case):
    task=get_task(case['key'])
    bad=_evaluate(task,case['answer'])
    assert bad[0]==0,(case['label'],bad)
    good=_evaluate(task,task.solution)
    assert good[0]==1,(case['label'],good)
