"""test_1996_baseline_przechodzi — wyodrębnione z tests/test_shard10_f0483_patch_reversible.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-u-diff-patch")


def test_baseline_przechodzi():
    odp = ("JSON Patch (RFC 6902) z operacją test jako sprawdzeniem warunku; merge patch (7386) "
           "to zastąpienie. Tablice po indeksie psują się przy wstawieniu, po wartościach "
           "niejednoznaczne. Test nie zachowuje wartości, więc rollback wymaga baseline — "
           "zapisanych starych wartości albo poprzedniej wersji.")
    assert _evaluate(TASK, odp)[0] == 1.0

