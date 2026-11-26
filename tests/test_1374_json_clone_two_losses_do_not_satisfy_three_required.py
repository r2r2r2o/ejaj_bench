"""test_1374_json_clone_two_losses_do_not_satisfy_three_required — wyodrębnione z tests/test_shard07_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_json_clone_two_losses_do_not_satisfy_three_required():
    answer='JSON gubi Map i Set. Lepsze jest structuredClone.'
    assert _evaluate(get_task('js-json-clone'),answer)[0] < PASS_THRESHOLD

