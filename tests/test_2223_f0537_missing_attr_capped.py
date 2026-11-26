"""test_2223_f0537_missing_attr_capped — wyodrębnione z tests/test_shard10_f0537_distinct_contract.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-kontrakt")


def test_f0537_missing_attr_capped():
    assert _evaluate(TASK, "Kontrakt to zwykły interfejs C# bez atrybutów.")[0] <= 0.5

