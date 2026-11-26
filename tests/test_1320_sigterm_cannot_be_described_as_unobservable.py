"""test_1320_sigterm_cannot_be_described_as_unobservable — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('answer',[
 'SIGTERM nie można go przechwycić ani obsłużyć. SIGKILL nie można przechwycić i zabija natychmiast. Cierpią zasoby.',
 'SIGTERM nie da się przechwycić i służy do zakończenia. SIGKILL nie można przechwycić i zabija natychmiast. Cierpią zasoby.',
])
def test_sigterm_cannot_be_described_as_unobservable(answer):
    score,detail=_evaluate(get_task('linux-procesy'),answer)
    assert score < PASS_THRESHOLD, detail

