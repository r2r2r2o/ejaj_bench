import json
from pathlib import Path
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate

KEYS=('basic-llm-definicja','basic-token','rx-greedy','llm-top-k-nucleus')
answers=json.loads((Path(__file__).parent/'f0203_original_answers.json').read_text())
@pytest.mark.parametrize('key',KEYS)
def test_original_good_reference_and_prompt(key):
 t=get_task(key)
 assert _evaluate(t,answers[key])[0]==1
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3
