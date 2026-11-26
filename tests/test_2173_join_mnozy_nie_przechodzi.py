"""test_2173_join_mnozy_nie_przechodzi — wyodrębnione z tests/test_shard10_f0524_overlap.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-v-relacja-wiele-do-wielu")


OLD = ("Przy relacji wiele-do-wiele wiersze są mnożone przez liczbę dopasowań jak w join — "
       "fizyczne wiersze się mnożą, stąd podwojenia. Model: unikalny klucz wymiaru, tabela "
       "pośrednicząca, agregacja po ziarnie z grupowaniem; filtr propaguje się po relacji.")


def test_join_mnozy_nie_przechodzi():
    assert _evaluate(TASK, OLD)[0] < 2 / 3

