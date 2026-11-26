"""test_0413_original_and_reference — wyodrębnione z tests/test_audit_replay_0024_0103.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

cases=json.loads((Path(__file__).parent/'f0024_f0103_original_answers.json').read_text())


@pytest.mark.parametrize('case',cases,ids=lambda c:c['finding']+'-'+c['label'])
def test_original_and_reference(case):
 t=get_task(case['key'])
 score,_=_evaluate(t,case['answer'])
 assert score==case['score']
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

