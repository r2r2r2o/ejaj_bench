"""test_0241_original_rejected_and_reference_passes — wyodrębnione z tests/test_audit_heapq_original_sandbox.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

CASES=json.loads((Path(__file__).parent/'f0251_f0253_original.json').read_text())


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['label'])
def test_original_rejected_and_reference_passes(case):
    task=get_task(case['key'])
    assert _evaluate(task,case['answer'])[0]==0
    assert _evaluate(task,'```python\n'+task.solution+'\n```')[0]==1

