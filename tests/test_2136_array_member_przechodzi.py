"""test_2136_array_member_przechodzi — wyodrębnione z tests/test_shard10_f0515_record_shallow.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-v-record-vs-klasa")


ARRAY = ("Record ma równość wartościową (strukturalną) — Equals i GetHashCode liczą się "
         "z zawartości pól. Ale dla pól tablicowych równość jest płytka: dwie identyczne "
         "tablice to różne referencje, więc identyczne dane dają różne hashe i osobne "
         "wpisy w słowniku.")


def test_array_member_przechodzi():
    assert _evaluate(TASK, ARRAY)[0] == 1.0

