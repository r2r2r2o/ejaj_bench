"""test_0415_original — wyodrębnione z tests/test_audit_replay_0029_0062.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

CASES=json.loads((Path(__file__).parent/'f0029_f0062_original.json').read_text())


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['label'])
def test_original(case):
    task=get_task(case['key']);bad=case['label']=='swapped-or-xor'
    assert (_evaluate(task,case['answer'])[0]>=2/3) != bad
    assert _evaluate(task,task.solution)[0]==1
    assert _evaluate(task,task.prompt)[0]<2/3

