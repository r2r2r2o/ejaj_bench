"""test_2144_odwrocona_strzalka_nie_przechodzi — wyodrębnione z tests/test_shard10_f0517_star_arrow.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-model-gwiazda")


REVERSED = ("Zalecany schemat to gwiazda: centralna tabela faktów i wymiary. Relacja jeden "
            "do wielu, ale filtr płynie od faktu do wymiaru (kierunek single od wiele do 1).")


def test_odwrocona_strzalka_nie_przechodzi():
    assert _evaluate(TASK, REVERSED)[0] < 2 / 3

