"""Regresja F0520: pbi-v-kontekst-filtru — nadpisywanie, nie dokładanie.

CALCULATE nadpisuje filtr zewnętrzny na tej samej kolumnie; KEEPFILTERS
daje przecięcie. Teza „zawsze się nakłada" zbijana do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-v-kontekst-filtru")
OVERWRITE = ("Filtr jawny w CALCULATE nadpisuje (overwrite) filtr zewnętrzny na tej samej "
             "kolumnie, a KEEPFILTERS daje przecięcie (intersection). Filtry z innych kolumn "
             "i podział na kategorie w wierszu zostają, więc wynik zależy od osi wizualizacji.")
LAYERS = ("Miara liczy się w kontekście filtrów wizualizacji. Filtr nałożony jawnie w formule "
          "zawsze nakłada się na kontekst zewnętrzny i nigdy nie nadpisuje, więc wynik zależy "
          "od podziału na kategorie w wierszu.")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_nadpisywanie_przechodzi():
    assert _evaluate(TASK, OVERWRITE)[0] == 1.0


def test_zawsze_naklada_nie_przechodzi():
    assert _evaluate(TASK, LAYERS)[0] < 2 / 3
