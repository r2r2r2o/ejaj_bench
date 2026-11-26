"""test_0430_original_and_corrected — wyodrębnione z tests/test_audit_replay_0111_0138.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

CASES=json.loads((Path(__file__).parent/'f0111_f0138_original.json').read_text())


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding'])
def test_original_and_corrected(case):
    t=get_task(case['key'])
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,case['old_solution'])[0]<2/3
    if case['finding'] in ('F0111','F0113','F0124','F0131'):
        assert _evaluate(t,case['answer'])[0]>=2/3

