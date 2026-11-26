"""test_0087_original_counterexamples — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

cases=json.loads((Path(__file__).parent/'counterexamples_f0250_0253.json').read_text())


@pytest.mark.parametrize('fid', ['F0250','F0252'])
def test_original_counterexamples(fid):
    case=next(c for c in cases if c['id']==fid)
    task=get_task(case['key'])
    assert _evaluate(task,case['answer'])[0] == 0
    assert _evaluate(task,task.solution)[0] == 1

