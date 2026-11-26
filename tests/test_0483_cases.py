"""test_0483_cases — wyodrębnione z tests/test_audit_replay_0213_0239.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

CASES=json.loads((Path(__file__).parent/'f0213_f0239_original.json').read_text())


BAD=('root-no-', 'missing-', 'proto-wrong-', 'reference-', 'wrong-')


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['key']+'-'+c['label'])
def test_cases(case):
    t=get_task(case['key'])
    assert (_evaluate(t,case['answer'])[0]>=2/3) is not case['label'].startswith(BAD)
    assert _evaluate(t,t.solution)[0]>=2/3

