"""test_1321_sigterm_sigkill_contrast_in_same_sentence — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_sigterm_sigkill_contrast_in_same_sentence():
    answer='SIGTERM można przechwycić i posprzątać, a SIGKILL nie można przechwycić i zabija natychmiast; mogą pozostać zasoby.'
    score,detail=_evaluate(get_task('linux-procesy'),answer)
    assert score==1,detail

