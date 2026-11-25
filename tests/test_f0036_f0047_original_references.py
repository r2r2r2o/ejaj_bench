"""Siedem oryginalnych wzorców i poprawki: statycznie, bez GCP i kompilatora Kotlin."""
import json
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
CASES=json.loads((Path(__file__).parent/'f0036_f0047_original_references.json').read_text())
@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding'])
def test_history_and_corrected(case):
    t=get_task(case['key'])
    assert _evaluate(t,case['answer'])[0]<2/3
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.prompt)[0]<2/3
