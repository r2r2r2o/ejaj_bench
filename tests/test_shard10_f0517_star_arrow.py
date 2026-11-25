"""Regresja F0517: pbi-model-gwiazda — strzałka wymiar→fakt.

Odwrócony kierunek (filtr od faktu do wymiaru) dawał 1.0 przy wszystkich
cue kardynalności. Strażnik kierunku tnie do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-model-gwiazda")
REVERSED = ("Zalecany schemat to gwiazda: centralna tabela faktów i wymiary. Relacja jeden "
            "do wielu, ale filtr płynie od faktu do wymiaru (kierunek single od wiele do 1).")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_odwrocona_strzalka_nie_przechodzi():
    assert _evaluate(TASK, REVERSED)[0] < 2 / 3


def test_dobry_kierunek_przechodzi():
    odp = ("Schemat gwiazdy: fakty i wymiary, relacja jeden do wielu, wymiar po stronie 1, "
           "filtr płynie od wymiaru do faktu (single).")
    assert _evaluate(TASK, odp)[0] == 1.0
