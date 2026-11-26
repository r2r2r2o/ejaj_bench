"""test_2222_f0537_distinct_contract_is_1 — wyodrębnione z tests/test_shard10_f0537_distinct_contract.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-kontrakt")


NEG = (
    "Kontrakt WCF to interfejs (interface) oznaczony [ServiceContract] "
    "z metodami [OperationContract]: [ServiceContract] public interface "
    "IKalkulator { [OperationContract] int Mnoz(int x, int y); }. ServiceContract "
    "opisuje serwis, OperationContract wystawia operacje."
)


def test_f0537_distinct_contract_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0

