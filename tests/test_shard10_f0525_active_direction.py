"""Regresja F0525: powerbi-v-relacja-nieaktywna — aktywna wystarcza.

Prompt mówi o jednej relacji i pyta o kierunek; grupy żądały nieaktywnej
i USERELATIONSHIP (temat wielu dróg). Aktywna jednokierunkowa daje 1.0.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("powerbi-v-relacja-nieaktywna")
ACTIVE_ONLY = ("Jedna aktywna relacja jednokierunkowa filtruje od strony jeden do wiele; "
               "wizualizacja nie reaguje, bo filtr z wymiaru po złej stronie nie przepływa. "
               "Decyduje kierunek filtrowania i aktywność relacji.")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_aktywna_jednokierunkowa_przechodzi():
    assert _evaluate(TASK, ACTIVE_ONLY)[0] == 1.0


def test_bez_kierunku_nie_przechodzi():
    odp = "Relacja jest aktywna i filtr przepływa do wizualizacji."
    assert _evaluate(TASK, odp)[0] < 2 / 3
