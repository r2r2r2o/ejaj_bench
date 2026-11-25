"""Regresja F0522: pbi-h-kolumna-obliczana — RELATED patrzy pod prąd.

RELATED to lookup wiele-do-jednego z wiersza faktu, osobny od kierunku
filtra (jeden-do-wielu). Teza o „kierunku zgodnym" zbijana do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-h-kolumna-obliczana")
LOOKUP = ("RELATED to odszukanie wiele-do-jednego z bieżącego wiersza faktu w kontekście "
          "wiersza — lookup po kluczu relacji, niezależnie od tego, że zwykły filtr płynie "
          "jeden-do-wielu. Agregacja po wierszach potomnych bywa kolumną (stała przy "
          "odświeżeniu) albo miarą w obliczeniach z filtrami.")
OLD = ("Kolumna liczy w kontekście wiersza, bieżący wiersz. Wartość z powiązanej tabeli "
       "przez odszukanie related po kluczu relacji i działa to tylko w kierunku zgodnym "
       "z relacją. Agregacja po wielu wierszach wymaga miary w obliczeniach.")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_lookup_przechodzi():
    assert _evaluate(TASK, LOOKUP)[0] == 1.0


def test_kierunek_zgodny_nie_przechodzi():
    assert _evaluate(TASK, OLD)[0] < 2 / 3
