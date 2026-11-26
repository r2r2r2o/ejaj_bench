"""test_0086_registry_rejects_counterexample_and_accepts_reference — wyodrębnione z tests/test_audit_heapq_integrated.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

cases = json.loads((Path(__file__).parent/'counterexamples_f0250_0253.json').read_text())


cases = [f for f in cases if f['id'] in ('F0251','F0253')]


@pytest.mark.parametrize('case',cases,ids=lambda x:x['label'])
def test_registry_rejects_counterexample_and_accepts_reference(case):
    task=get_task(case['key'])
    bad=_evaluate(task,case['answer'])
    assert bad[0]==0,(case['label'],bad)
    good=_evaluate(task,task.solution)
    assert good[0]==1,(case['label'],good)

