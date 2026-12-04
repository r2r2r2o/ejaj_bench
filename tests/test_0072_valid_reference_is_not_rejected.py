"""test_0072_valid_reference_is_not_rejected — wyodrębnione z tests/test_audit_grader_early_exit.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.v3.reference import reference_solution
import pytest

@pytest.mark.parametrize('key',['kod-fizzbuzz','rx-replace-format','py-generator-fib'])
def test_valid_reference_is_not_rejected(key):
    task=get_task(key)
    assert task is not None
    reference = reference_solution(task)
    assert reference is not None
    assert _evaluate(task, reference)[0] == 1

