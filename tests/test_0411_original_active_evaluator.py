"""test_0411_original_active_evaluator — wyodrębnione z tests/test_audit_replay_0020_0027.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

CASES=json.loads((Path(__file__).parent/'f0020_f0027_original.json').read_text())


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['label'])
def test_original_active_evaluator(case):
    task=get_task(case['key'])
    good=case['label'] in ('correct-concise','correct-requested')
    assert (_evaluate(task,case['answer'])[0]>=2/3)==good
    assert _evaluate(task,task.solution)[0]==1
    assert _evaluate(task,task.prompt)[0]<2/3

