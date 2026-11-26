"""test_0493_prompt_and_reference_quality — wyodrębnione z tests/test_audit_replay_0272_0286.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

CASES=json.loads((Path(__file__).parent/'f0272_f0286_original.json').read_text())


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding'])
def test_prompt_and_reference_quality(case):
    t=get_task(case['key'])
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.prompt)[0]<2/3

