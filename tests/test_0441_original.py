"""test_0441_original — wyodrębnione z tests/test_audit_replay_0160_0211.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

cases=json.loads((Path(__file__).parent/'f0160_f0210_f0211_original_answers.json').read_text())


@pytest.mark.parametrize('case',cases,ids=lambda c:c['finding']+'-'+c['label'])
def test_original(case):
 task=get_task(case['key'])
 assert _evaluate(task,case['answer'])[0]==case['score']
 assert _evaluate(task,task.solution)[0]==1

