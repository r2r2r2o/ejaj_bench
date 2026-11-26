"""test_1373_json_clone_map_set_and_bigint_are_three_different_losses — wyodrębnione z tests/test_shard07_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_json_clone_map_set_and_bigint_are_three_different_losses():
    answer='JSON gubi Map i Set, a dla BigInt rzuca wyjątek. Lepsze jest structuredClone.'
    score,detail=_evaluate(get_task('js-json-clone'),answer)
    assert score==1,detail

