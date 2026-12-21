"""test_0979_reproduced_case_and_current_reference — wyodrębnione z tests/test_main_executable_replays.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from fixture_paths import FIXTURES
import json

cases=json.loads((FIXTURES/'f0034_f0133_original_observations.json').read_text())


EXPECTED={
 'F0034':0,'F0035':0,'F0054':0,'F0063':1,
 'F0121':0,'F0122':1,'F0127':0,'F0129':0,'F0133':0,
}
# F0129: pakiet bez przypadku dodatniego dla członka nie wykrywa rabatu 10% zamiast 15%.


@pytest.mark.parametrize('case',cases,ids=lambda c:c['finding']+'-'+c['key']+'-'+c['label'])
def test_reproduced_case_and_current_reference(case):
    task=get_task(case['key'])
    if case['finding'] in ('F0105','F0108'):
        expected=1 if case['label']=='valid-alternative' else 0
    else:
        expected=EXPECTED[case['finding']]
    assert _evaluate(task,case['answer'])[0]==expected
    assert _evaluate(task,task.solution)[0]==1

