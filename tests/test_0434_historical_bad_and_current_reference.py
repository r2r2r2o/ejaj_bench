"""test_0434_historical_bad_and_current_reference — wyodrębnione z tests/test_audit_replay_0126_0142.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from fixture_paths import FIXTURES
from localbench.quality import _evaluate
from localbench.tasks import get_task
import json
import pytest

cases=[]


for fid in ('f0126','f0128','f0142'):
 for case in json.loads((FIXTURES/(fid+'_original_answers.json')).read_text()):
  case['finding']=fid
  cases.append(case)


@pytest.mark.parametrize('case',cases,ids=lambda c:c['finding']+'-'+c['key'])
def test_historical_bad_and_current_reference(case):
 t=get_task(case['key'])
 assert _evaluate(t,case['answer'])[0]<2/3
 # Odstępstwo od „verbatim”: referencję oceniamy przez `reference_solution`
 # (właściciel reguły ogrodzeń, A25). Gołe `t.solution` omija ogrodzenie i dla
 # zadań z `python_require_single_block` (`kod-statystyki`, `kod-fizzbuzz`) dawało
 # 0,00 zamiast 1,00 — to wada wywołania, nie rejestru.
 from localbench.v3.reference import reference_solution
 assert _evaluate(t,reference_solution(t))[0]==1

