"""Odtworzenia dawnych przykładów wykonywalnych na aktywnym rejestrze."""
import json
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

cases=json.loads((Path(__file__).parent/'f0160_f0210_f0211_original_answers.json').read_text())
@pytest.mark.parametrize('case',cases,ids=lambda c:c['finding']+'-'+c['label'])
def test_original(case):
 task=get_task(case['key'])
 assert _evaluate(task,case['answer'])[0]==case['score']
 assert _evaluate(task,task.solution)[0]==1
