"""test_1623_state_refusal_zero — wyodrębnione z tests/test_shard09_f0394_terraform_prose.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_state_refusal_zero():
    assert _evaluate(get_task('tf-state'), 'Nie wiem.')[0] == 0.0

