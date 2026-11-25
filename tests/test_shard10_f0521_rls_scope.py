"""Regresja F0521: pbi-v-bezpieczenstwo-wierszy — RLS z umiarem.

Nie każda tabela potrzebuje reguły (propagacja), a mapowanie jest tylko
dla ról dynamicznych. Absoluty „każda tabela / obowiązkowe mapowanie"
zbijane do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-v-bezpieczenstwo-wierszy")
SCOPED = ("Dostęp przez role RLS z regułami na poziomie wierszy dla konsumentów-Viewer; "
          "reguły tylko tam gdzie potrzebne (propagacja przez relacje), mapowanie w tabeli "
          "słownika przy rolach dynamicznych, a role statyczne to osobny wybór. Weryfikacja: "
          "testować z konta docelowego, sprawdzać ścieżki filtra i obejścia przez kierunek relacji.")
OLD = ("Dostęp przez role z regułami na poziomie wierszy z tożsamości użytkownika. Reguły "
       "muszą pokrywać wszystkie tabele — każda tabela musi mieć regułę, a mapowanie jest "
       "obowiązkowe w słowniku. Weryfikacja kontem docelowym, obejścia przez relacje, "
       "przypadek graniczny.")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_zawężony_rls_przechodzi():
    assert _evaluate(TASK, SCOPED)[0] == 1.0


def test_stare_absoluty_nie_przechodza():
    assert _evaluate(TASK, OLD)[0] < 2 / 3
