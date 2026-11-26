"""test_1995_test_jako_odwracalnosc_nie_przechodzi — wyodrębnione z tests/test_shard10_f0483_patch_reversible.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-u-diff-patch")


def test_test_jako_odwracalnosc_nie_przechodzi():
    odp = ("JSON Patch (RFC 6902) to lista operacji add/remove/replace z operacją test, czyli "
           "sprawdzeniem warunku przed zmianą, dzięki czemu łatka jest odwracalna i bezpieczna "
           "przy konflikcie. Merge Patch (7386) to zastąpienie fragmentów. Problemy: tablice "
           "po indeksie psują się przy wstawieniu, po wartościach bywają niejednoznaczne; "
           "rollback i cofnięcie wymaga testu.")
    assert _evaluate(TASK, odp)[0] < 2 / 3

