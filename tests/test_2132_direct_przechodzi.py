"""test_2132_direct_przechodzi — wyodrębnione z tests/test_shard10_f0514_value_copy_semantics.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-h-struktura-vs-klasa")


DIRECT = ("Struktura jest typem wartościowym (value type): przy przekazaniu do metody "
          "powstaje kopia całej struktury, więc zmiana pola działa na kopii. Klasa to typ "
          "referencyjny: kopiowana jest tylko referencja na ten sam obiekt, więc zmiana "
          "jest widoczna.")


def test_direct_przechodzi():
    assert _evaluate(TASK, DIRECT)[0] == 1.0

