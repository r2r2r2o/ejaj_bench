"""test_2172_nakladanie_przechodzi — wyodrębnione z tests/test_shard10_f0524_overlap.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-v-relacja-wiele-do-wielu")


OVERLAP = ("Relacja w Power BI propaguje filtry, nie mnoży fizycznych wierszy: kwoty nakładają "
           "się przez wspólne członkostwo w grupach (overlapping), więc sumy są nieaddytywne "
           "bez duplikowania wierszy w komórce. Unikalny klucz wymiaru; rozwiązanie: tabela "
           "pośrednicząca (most) albo reguła alokacji; agregacja po właściwym ziarnie z grupowaniem.")


def test_nakladanie_przechodzi():
    assert _evaluate(TASK, OVERLAP)[0] == 1.0

