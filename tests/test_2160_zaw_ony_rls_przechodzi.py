"""test_2160_zaw_ony_rls_przechodzi — wyodrębnione z tests/test_shard10_f0521_rls_scope.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-v-bezpieczenstwo-wierszy")


SCOPED = ("Dostęp przez role RLS z regułami na poziomie wierszy dla konsumentów-Viewer; "
          "reguły tylko tam gdzie potrzebne (propagacja przez relacje), mapowanie w tabeli "
          "słownika przy rolach dynamicznych, a role statyczne to osobny wybór. Weryfikacja: "
          "testować z konta docelowego, sprawdzać ścieżki filtra i obejścia przez kierunek relacji.")


def test_zawężony_rls_przechodzi():
    assert _evaluate(TASK, SCOPED)[0] == 1.0

