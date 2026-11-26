"""test_2137_stary_absolut_nie_przechodzi — wyodrębnione z tests/test_shard10_f0515_record_shallow.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-v-record-vs-klasa")


OLD = ("Record ma wartościową strukturalną równość — Equals i GetHashCode liczą się "
       "z zawartości wszystkich pól. W słowniku to zwykle pożądane, ale mutowalny klucz "
       "psuje hash, więc rekordy robi się niemutowalne (init, with).")


def test_stary_absolut_nie_przechodzi():
    assert _evaluate(TASK, OLD)[0] < 2 / 3

