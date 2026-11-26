"""test_1060_0036_to_0040_gcp_reference_and_prompt — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key', [
    'gcp-h-rola-podstawowa', 'gcp-v-iam-dziedziczenie',
    'gcp-v-prywatne-polaczenie', 'gcp-v-limity-kwoty',
    'gcp-h-klucz-konta-serwisowego',
])
def test_0036_to_0040_gcp_reference_and_prompt(key):
    task = get_task(key)
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < 0.5

