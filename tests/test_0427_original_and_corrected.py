"""test_0427_original_and_corrected — wyodrębnione z tests/test_audit_replay_0076_0100.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

CASES=json.loads((Path(__file__).parent/'f0076_f0100_original_references.json').read_text())


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding'])
def test_original_and_corrected(case):
    t=get_task(case['key'])
    assert _evaluate(t,case['answer'])[0]<2/3
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.prompt)[0]<2/3

