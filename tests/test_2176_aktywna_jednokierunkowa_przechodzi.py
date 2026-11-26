"""test_2176_aktywna_jednokierunkowa_przechodzi — wyodrębnione z tests/test_shard10_f0525_active_direction.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("powerbi-v-relacja-nieaktywna")


ACTIVE_ONLY = ("Jedna aktywna relacja jednokierunkowa filtruje od strony jeden do wiele; "
               "wizualizacja nie reaguje, bo filtr z wymiaru po złej stronie nie przepływa. "
               "Decyduje kierunek filtrowania i aktywność relacji.")


def test_aktywna_jednokierunkowa_przechodzi():
    assert _evaluate(TASK, ACTIVE_ONLY)[0] == 1.0

