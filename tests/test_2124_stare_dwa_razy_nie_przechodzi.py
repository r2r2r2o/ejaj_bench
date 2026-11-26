"""test_2124_stare_dwa_razy_nie_przechodzi — wyodrębnione z tests/test_shard10_f0512_linq_counts.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-u-linq-lazy")


OLD = ("Predykat wykona się DWA RAZY — raz na każde wyliczenie (Count()), bo LINQ jest "
       "odroczone (deferred execution). A i b mogą się różnić, bo zmienił się stan źródła. "
       "ToList() materializuje wynik (bufor), a wykryć to można licznikiem w predykacie "
       "albo profilowaniem.")


def test_stare_dwa_razy_nie_przechodzi():
    assert _evaluate(TASK, OLD)[0] < 2 / 3

