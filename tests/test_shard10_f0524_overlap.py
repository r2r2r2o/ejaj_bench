"""Regresja F0524: pbi-v-relacja-wiele-do-wielu — nakładanie, nie JOIN.

Relacja propaguje filtry; zawyżenia to overlapping członkostwa w grupach
(nieaddytywne sumy), nie mnożenie fizycznych wierszy. Teza JOIN-mnożenia
zbijana do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-v-relacja-wiele-do-wielu")
OVERLAP = ("Relacja w Power BI propaguje filtry, nie mnoży fizycznych wierszy: kwoty nakładają "
           "się przez wspólne członkostwo w grupach (overlapping), więc sumy są nieaddytywne "
           "bez duplikowania wierszy w komórce. Unikalny klucz wymiaru; rozwiązanie: tabela "
           "pośrednicząca (most) albo reguła alokacji; agregacja po właściwym ziarnie z grupowaniem.")
OLD = ("Przy relacji wiele-do-wiele wiersze są mnożone przez liczbę dopasowań jak w join — "
       "fizyczne wiersze się mnożą, stąd podwojenia. Model: unikalny klucz wymiaru, tabela "
       "pośrednicząca, agregacja po ziarnie z grupowaniem; filtr propaguje się po relacji.")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_nakladanie_przechodzi():
    assert _evaluate(TASK, OVERLAP)[0] == 1.0


def test_join_mnozy_nie_przechodzi():
    assert _evaluate(TASK, OLD)[0] < 2 / 3
