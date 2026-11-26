"""test_1669_property_level_correction_full_credit — wyodrębnione z tests/test_shard09_f0406_property_tracking.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY_A = 'ef-v-tracking-nadpisuje-zmiany'


PROPERTY_LEVEL = (
    "EF śledzi na poziomie właściwości względem snapshotu; niezmieniona lokalnie cena nie trafia do SET. "
    "Utrata tylko przy konflikcie o to samo pole albo pełnym Update na odłączonej encji. Wykrycie: RowVersion, "
    "wyjątek DbUpdateConcurrencyException; obsługa: odśwież, scal albo pokaż komunikat."
)


def test_property_level_correction_full_credit():
    # było 0.5 raw → 0 effective
    assert _evaluate(get_task(KEY_A), PROPERTY_LEVEL)[0] == 1.0

