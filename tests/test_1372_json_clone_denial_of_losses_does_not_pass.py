"""test_1372_json_clone_denial_of_losses_does_not_pass — wyodrębnione z tests/test_shard07_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_json_clone_denial_of_losses_does_not_pass():
    answer='JSON nie gubi undefined, funkcji ani Date; zawsze kopiuje je poprawnie. structuredClone jest gorsze.'
    assert _evaluate(get_task('js-json-clone'),answer)[0] < PASS_THRESHOLD

