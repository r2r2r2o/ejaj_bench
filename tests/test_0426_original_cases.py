"""test_0426_original_cases — wyodrębnione z tests/test_audit_replay_0070_0140.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

CASES=json.loads((Path(__file__).parent/'f0070_f0140_original.json').read_text())


BAD_FINDINGS={'F0110','F0118','F0119','F0125','F0134'}


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['key']+'-'+c['label'])
def test_original_cases(case):
    t=get_task(case['key'])
    expected=case['finding'] not in BAD_FINDINGS and case['label']!='inline-invalid-list'
    assert (_evaluate(t,case['answer'])[0]>=2/3)==expected
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.prompt)[0]<2/3

