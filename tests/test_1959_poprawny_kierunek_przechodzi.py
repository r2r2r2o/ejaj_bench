"""test_1959_poprawny_kierunek_przechodzi — wyodrębnione z tests/test_shard10_f0475_brand_direction.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-v-typ-znacznikowy")


def test_poprawny_kierunek_przechodzi():
    odp = ("Branded (opaque): UserId = string & { __brand }. UserId nie pasuje do OrderId, ale jako "
           "podtyp przypisze się do string. Brand jest erased, więc tworzenie wymaga rzutowania "
           "as UserId, a dane sprawdza walidacja w runtime.")
    assert _evaluate(TASK, odp)[0] == 1.0

