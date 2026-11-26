"""test_0422_original_cases — wyodrębnione z tests/test_audit_replay_0042_0068.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

CASES=json.loads((Path(__file__).parent/'f0042_f0068_original.json').read_text())


BAD={'missing-permission','project-wide-role','no-revocation','missing-resource-role','wrong-percent','superset','wrong-disjunction','missing-minus-one','wrong-consequent'}


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['label'])
def test_original_cases(case):
    task=get_task(case['key'])
    assert (_evaluate(task,case['answer'])[0]>=2/3)==(case['label'] not in BAD)
    assert _evaluate(task,task.solution)[0]==1
    assert _evaluate(task,task.prompt)[0]<2/3

