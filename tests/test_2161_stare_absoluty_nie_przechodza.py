"""test_2161_stare_absoluty_nie_przechodza — wyodrębnione z tests/test_shard10_f0521_rls_scope.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-v-bezpieczenstwo-wierszy")


OLD = ("Dostęp przez role z regułami na poziomie wierszy z tożsamości użytkownika. Reguły "
       "muszą pokrywać wszystkie tabele — każda tabela musi mieć regułę, a mapowanie jest "
       "obowiązkowe w słowniku. Weryfikacja kontem docelowym, obejścia przez relacje, "
       "przypadek graniczny.")


def test_stare_absoluty_nie_przechodza():
    assert _evaluate(TASK, OLD)[0] < 2 / 3

