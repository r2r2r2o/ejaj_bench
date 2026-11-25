"""Regresja F0518: pbi-pulapka-dax-filtr — ALLSELECTED honoruje wybór.

Teza o niezależności od krajalnicy (selected total = grand total) dawała
1.0. Strażnik tnie ją do 0.5; wzorzec używa ALL w mianowniku.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-pulapka-dax-filtr")
SLICER_IND = ("Mianownik z ALLSELECTED ignoruje wybór w krajalnicy i zawsze daje sumę całkowitą "
              "niezależnie od zaznaczonych kategorii — DIVIDE z CALCULATE i REMOVEFILTERS "
              "w mianowniku, kontekst filtru wyczyszczony.")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_niezaleznosc_od_krajalnicy_nie_przechodzi():
    assert _evaluate(TASK, SLICER_IND)[0] < 2 / 3


def test_all_w_mianowniku_przechodzi():
    odp = ("Bez czyszczenia mianownik liczy to samo co licznik. Poprawnie: DIVIDE(SUM(kwota), "
           "CALCULATE(SUM(kwota), ALL(tabela))) — ALL czyści kontekst filtru w mianowniku.")
    assert _evaluate(TASK, odp)[0] == 1.0
