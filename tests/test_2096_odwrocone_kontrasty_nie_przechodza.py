"""test_2096_odwrocone_kontrasty_nie_przechodza — wyodrębnione z tests/test_shard10_f0505_dotnet_directions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-dotnet-pojecia")


REVERSED = ("struct to typ referencyjny (sterta), class to typ wartościowy (stos).\n"
            "IEnumerable tłumaczy drzewo wyrażeń na SQL, IQueryable wylicza dane w pamięci.\n"
            "ValueTask zawsze alokuje na stercie, Task unika alokacji.")


def test_odwrocone_kontrasty_nie_przechodza():
    assert _evaluate(TASK, REVERSED)[0] < 2 / 3

