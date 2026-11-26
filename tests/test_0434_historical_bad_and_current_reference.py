"""test_0434_historical_bad_and_current_reference — wyodrębnione z tests/test_audit_replay_0126_0142.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
from localbench.quality import _evaluate
from localbench.tasks import get_task
import json
import pytest

cases=[]


for fid in ('f0126','f0128','f0142'):
 for case in json.loads((Path(__file__).parent/(fid+'_original_answers.json')).read_text()):
  case['finding']=fid
  cases.append(case)


@pytest.mark.parametrize('case',cases,ids=lambda c:c['finding']+'-'+c['key'])
def test_historical_bad_and_current_reference(case):
 t=get_task(case['key'])
 assert _evaluate(t,case['answer'])[0]<2/3
 assert _evaluate(t,t.solution)[0]==1

