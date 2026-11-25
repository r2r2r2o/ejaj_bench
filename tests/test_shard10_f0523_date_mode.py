"""Regresja F0523: pbi-h-tabela-kalendarza — oznaczenie dla klasyki.

Tryby kalendarzowe rządzą się inaczej; powtórzone daty unieważniają klucz,
nie mnożą wierszy. Absoluty zbijane do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-h-tabela-kalendarza")
QUALIFIED = ("Funkcje czasu potrzebują ciągłej tabeli dat bez luk, z kolumnami rok, miesiąc, "
             "kwartał, dzień, powiązanej relacją z faktami. Oznaczenie jako tabela dat jest "
             "wymagane w klasycznym time intelligence; powtórzone daty unieważniają klucz "
             "tabeli dat.")
OLD = ("Funkcje okresów wymagają tabeli dat oznaczonej jako taka, ciągłej bez luk, z kolumnami "
       "rok, miesiąc, kwartał, dzień, powiązanej z faktami. Oznaczenie zawsze trzeba oznaczyć "
       "w każdym trybie; przy powtórzonych wartościach wiersze mnożone.")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_tryb_kwalifikowany_przechodzi():
    assert _evaluate(TASK, QUALIFIED)[0] == 1.0


def test_stare_absoluty_nie_przechodza():
    assert _evaluate(TASK, OLD)[0] < 2 / 3
