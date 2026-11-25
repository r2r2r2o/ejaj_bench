"""Sprawdzenie sześciu oryginalnych naruszeń; instr-json nie wykonuje kodu."""
import json
from pathlib import Path
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate

cases=json.loads((Path(__file__).parent/'f0186_original_answers.json').read_text())

@pytest.mark.parametrize('case',cases,ids=lambda c:c['key']+'-'+c['label'])
def test_original_bad_and_reference(case):
 t=get_task(case['key'])
 assert _evaluate(t,case['answer'])[0]==0
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3
