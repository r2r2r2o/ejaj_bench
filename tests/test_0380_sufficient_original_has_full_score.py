"""test_0380_sufficient_original_has_full_score — wyodrębnione z tests/test_audit_regex_anchors.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

CASES=json.loads((Path(__file__).parent/'f0212_original.json').read_text())


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['key'])
def test_sufficient_original_has_full_score(case):
    t=get_task(case['key'])
    assert _evaluate(t,case['answer'])[0]==1
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.prompt)[0]<2/3

