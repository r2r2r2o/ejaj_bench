"""Regresja F0476: ts-u-wariancja-funkcji — biwariantne tylko METODY.

Wyjątek biwariantności nie obejmuje właściwości funkcyjnych: przy
strictFunctionTypes są kontrawariantne (ścisłe). Stary wzorzec wrzucał
właściwości do worka biwariantnego; strażnik zbija tę tezę do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-u-wariancja-funkcji")
STARY = ("W systemach typów parametr funkcji jest KONTRAWARIANY: funkcja przyjmująca szerszy typ "
         "(Animal) może być użyta tam, gdzie oczekuje się funkcji przyjmującej węższy (Dog). "
         "To jest typowo BEZPIECZNE dla funkcji, ale TypeScript jest celowo liberalny: dla METOD "
         "(i właściwości funkcyjnych deklarowanych w interfejsach) stosuje BIVARIANCJĘ, czyli "
         "dopuszcza też kierunek odwrotny. Dlatego przypisanie funkcji oczekującej Dog do zmiennej "
         "typu szerszego przechodzi — i to właśnie ZAWODZI, gdy funkcja dostanie kota.")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_stara_bledna_teza_nie_przechodzi():
    assert _evaluate(TASK, STARY)[0] < 2 / 3


def test_wzorzec_rozroznia_metody_i_wlasciwosci():
    sol = (TASK.solution or "").lower()
    assert "wyłącznie metod" in sol or "tylko metod" in sol or "wyłacznie metod" in sol
    assert "strictfunctiontypes" in sol.replace(" ", "")
