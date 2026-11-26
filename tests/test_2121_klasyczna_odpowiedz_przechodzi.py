"""test_2121_klasyczna_odpowiedz_przechodzi — wyodrębnione z tests/test_shard10_f0511_struct_seed.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-h-struct-mutacja")


def test_klasyczna_odpowiedz_przechodzi():
    odp = ("Point to value type: list[0] zwraca kopię, więc zmiana ginie. Poprawnie: "
           "list[0] = nowa wartość (przypisanie przez indeks). Dla class list[0] zwraca "
           "referencję do tego samego obiektu — stąd pułapka tej samej składni.")
    assert _evaluate(TASK, odp)[0] == 1.0

