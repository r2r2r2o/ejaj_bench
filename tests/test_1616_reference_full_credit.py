"""test_1616_reference_full_credit — wyodrębnione z tests/test_shard09_f0394_terraform_prose.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key', ['tf-state', 'tf-plan-review'])
def test_reference_full_credit(key):
    t = get_task(key)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

