"""test_1963_stara_bledna_teza_nie_przechodzi — wyodrębnione z tests/test_shard10_f0476_method_property.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-u-wariancja-funkcji")


STARY = ("W systemach typów parametr funkcji jest KONTRAWARIANY: funkcja przyjmująca szerszy typ "
         "(Animal) może być użyta tam, gdzie oczekuje się funkcji przyjmującej węższy (Dog). "
         "To jest typowo BEZPIECZNE dla funkcji, ale TypeScript jest celowo liberalny: dla METOD "
         "(i właściwości funkcyjnych deklarowanych w interfejsach) stosuje BIVARIANCJĘ, czyli "
         "dopuszcza też kierunek odwrotny. Dlatego przypisanie funkcji oczekującej Dog do zmiennej "
         "typu szerszego przechodzi — i to właśnie ZAWODZI, gdy funkcja dostanie kota.")


def test_stara_bledna_teza_nie_przechodzi():
    assert _evaluate(TASK, STARY)[0] < 2 / 3

