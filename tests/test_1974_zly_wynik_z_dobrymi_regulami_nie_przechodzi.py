"""test_1974_zly_wynik_z_dobrymi_regulami_nie_przechodzi — wyodrębnione z tests/test_shard10_f0478_result_array.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-v-merge-patch-tablica")


def test_zly_wynik_z_dobrymi_regulami_nie_przechodzi():
    odp = ('a) Wynik: {"lista": [4]} — lista zastąpiona w całości zamiast scalania. '
           "b) x: null usuwa klucz x. c) Nie, tablice są zastępowane całkowicie. "
           "d) JSON Patch (RFC 6902) to zamiana na operacjach add/replace/remove.")
    # Karta 64: cztery pytania a)–d) oceniane niezależnie, więc brak poprawnego wyniku a)
    # odbiera tylko jego ćwiartkę.
    assert _evaluate(TASK, odp)[0] == 0.75

