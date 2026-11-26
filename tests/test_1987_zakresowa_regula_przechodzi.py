"""test_1987_zakresowa_regula_przechodzi — wyodrębnione z tests/test_shard10_f0481_null_scope.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-v-merge-patch-null")


def test_zakresowa_regula_przechodzi():
    odp = ("Patch rekurencyjnie łączy zagnieżdżone obiekty: x na null usuwa klucz, "
           '"y" zostaje 2. Tablica zastępowana całkowicie. Nowy klucz "c": 5. '
           "Null usuwa tylko jako wartość pola w obiekcie łatki — na root zastępuje "
           "cały dokument, a w tablicy zostaje elementem.")
    assert _evaluate(TASK, odp)[0] == 1.0

