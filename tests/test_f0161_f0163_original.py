"""Odtworzenia przykładów wykonywalnych z raportu, aktywny rejestr."""
import json
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

cases=json.loads((Path(__file__).parent/'f0161_f0163_original_answers.json').read_text())
@pytest.mark.parametrize('case',cases,ids=lambda c:c['finding']+'-'+c['key']+'-'+c['label'])
def test_original_and_current_reference(case):
    task=get_task(case['key'])
    assert _evaluate(task,case['answer'])[0]==case['score']
    assert _evaluate(task,task.solution)[0]==1
