"""test_2190_f0529_erase_contract_is_1 — wyodrębnione z tests/test_shard10_f0529_erase_contract.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-v-uniewaznienie-iteratora")


NEG = (
    "erase unieważnia (invalidat) iteratory od miejsca usunięcia; elementy za "
    "przesuwają się. Poprawnie: it = v.erase(it) ze zwracanym iteratorem (wynik "
    "erase) i bez i++ w tym obrocie; alternatywa std::remove_if + erase. Podwójny "
    "++i na ważnym iteratorze to osobny błąd (pominięty element, przeskok)."
)


def test_f0529_erase_contract_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0

