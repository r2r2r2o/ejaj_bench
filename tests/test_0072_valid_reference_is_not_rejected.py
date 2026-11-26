"""test_0072_valid_reference_is_not_rejected — wyodrębnione z tests/test_audit_grader_early_exit.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key',['kod-fizzbuzz','rx-replace-format','py-generator-fib'])
def test_valid_reference_is_not_rejected(key):
    task=get_task(key)
    assert _evaluate(task,task.solution)[0]==1

