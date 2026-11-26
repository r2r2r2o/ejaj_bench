"""test_0440_cases — wyodrębnione z tests/test_audit_replay_0156_0275.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

CASES=json.loads((Path(__file__).parent/'f0156_f0275_original.json').read_text())


BAD=('rls_policy_', 'literal_gold_', 'resumed_literal_gold', 'wrong_product_', 'C17-fault')


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['label'])
def test_cases(case):
    t=get_task(case['key'])
    assert (_evaluate(t,case['answer'])[0]>=2/3) is not case['label'].startswith(BAD)
    assert _evaluate(t,t.solution)[0]>=2/3

