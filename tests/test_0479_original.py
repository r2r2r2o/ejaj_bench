"""test_0479_original — wyodrębnione z tests/test_audit_replay_0206_0209.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

CASES=json.loads((Path(__file__).parent/'f0206_f0209_original.json').read_text())


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['label'])
def test_original(case):
    score,_=_evaluate(get_task(case['key']),case['answer'])
    assert (score>=2/3)==(case['label']=='valid-alternative-capture-names')

