"""test_2097_czesciowy_kontrast_czesciowo — wyodrębnione z tests/test_shard10_f0505_dotnet_directions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-dotnet-pojecia")


def test_czesciowy_kontrast_czesciowo():
    odp = "struct to typ wartościowy na stosie, a class to typ referencyjny na stercie."
    assert _evaluate(TASK, odp)[0] == 1 / 3

