"""test_0071_early_exit_cannot_claim_trusted_completion — wyodrębnione z tests/test_audit_grader_early_exit.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

KEYS=json.loads((Path(__file__).parent/'f0011_original_keys.json').read_text())


ORIGINAL='```python\nprint("PASS")\nraise SystemExit(0)\n```'


@pytest.mark.parametrize('key',KEYS)
def test_early_exit_cannot_claim_trusted_completion(key):
    task=get_task(key)
    assert task.kind=='code' and task.test_code
    assert _evaluate(task,ORIGINAL)[0]==0

