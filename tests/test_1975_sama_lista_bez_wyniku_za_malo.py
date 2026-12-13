"""test_1975_sama_lista_bez_wyniku_za_malo — wyodrębnione z tests/test_shard10_f0478_result_array.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-v-merge-patch-tablica")


def test_sama_lista_bez_wyniku_za_malo():
    odp = ("Lista jest zastępowana w całości zamiast scalania. x: null usuwa klucz. "
           "JSON Patch (RFC 6902) to zamiana na operacjach.")
    # Karta 64: cztery pytania a)–d) oceniane niezależnie, więc brak poprawnego wyniku a)
    # odbiera tylko jego ćwiartkę.
    assert _evaluate(TASK, odp)[0] == 0.75

