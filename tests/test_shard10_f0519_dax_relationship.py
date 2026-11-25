"""Regresja F0519: pbi-h-metryka-nie-liczy — brak ścieżki filtra.

SUMX po tej samej tabeli nie tworzy relacji; diagnoza to grupowanie,
relacje i nadpisania filtra. Teza „SUMX wystarczy" zbijana do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-h-metryka-nie-liczy")
MISSING_REL = ("Wiersze wizualizacji pochodzą z tabeli rozłącznej bez relacji, więc filtr nie "
               "dociera; SUMX po tej samej tabeli faktów nie tworzy ścieżki filtrowania. Trzeba "
               "relacji albo miary z kontekstem filtru; kolumna obliczana liczy na poziomie wiersza.")
SUMX_FIX = ("Kolumna obliczana liczy na poziomie wiersza przy odświeżaniu, a miara w kontekście "
            "filtrów w chwili zapytania. Aby uzyskać wartość dla wiersza, wystarczy przepisać "
            "sumę na SUMX — iterator wiersz po wierszu naprawi wynik.")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_brak_relacji_przechodzi():
    assert _evaluate(TASK, MISSING_REL)[0] == 1.0


def test_sumx_wystarczy_nie_przechodzi():
    assert _evaluate(TASK, SUMX_FIX)[0] < 2 / 3
