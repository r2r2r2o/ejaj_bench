"""test_0386_original_cases_against_active_prompt — wyodrębnione z tests/test_audit_replay_0001_0012.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

CASES=json.loads((Path(__file__).parent/'f0001_f0012_original.json').read_text())


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding'])
def test_original_cases_against_active_prompt(case):
    task=get_task(case['key']);score,_=_evaluate(task,case['answer'])
    # F0001: zadanie zostało wcześniej zmienione z odpływu 8h na 9h.
    accepted=case['finding'] in ('F0002','F0003','F0009','F0012')
    assert (score>=2/3)==accepted
    assert _evaluate(task,task.solution)[0]==1
    assert _evaluate(task,task.prompt)[0]<2/3

