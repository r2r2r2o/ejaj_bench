"""Ocena tekstowa oryginałów bez uruchamiania Kubernetes, gRPC, WPF ani Windows."""
import json
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
CASES=json.loads((Path(__file__).parent/'f0213_f0239_original.json').read_text())
BAD=('root-no-', 'missing-', 'proto-wrong-', 'reference-', 'wrong-')
@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['key']+'-'+c['label'])
def test_cases(case):
    t=get_task(case['key'])
    assert (_evaluate(t,case['answer'])[0]>=2/3) is not case['label'].startswith(BAD)
    assert _evaluate(t,t.solution)[0]>=2/3
