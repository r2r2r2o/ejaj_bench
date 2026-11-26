"""test_1986_absolutna_regula_nie_przechodzi — wyodrębnione z tests/test_shard10_f0481_null_scope.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-v-merge-patch-null")


def test_absolutna_regula_nie_przechodzi():
    odp = ("Patch przetwarzamy rekurencyjnie, klucz po kluczu. Zagnieżdżony obiekt łączy się: "
           'x ustawione na null usuwa klucz, a "y" pozostaje 2. Tablica to wartość atomowa — '
           'array zostaje całkowicie zastąpiony. Powstaje nowy klucz "c": 5. Uwaga: null nigdy '
           "nie ustawia wartości null — to zawsze usunięcie klucza.")
    assert _evaluate(TASK, odp)[0] < 2 / 3

