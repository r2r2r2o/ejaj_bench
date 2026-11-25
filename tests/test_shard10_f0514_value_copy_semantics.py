"""Regresja F0514: cs-h-struktura-vs-klasa — semantyka, nie fixy.

Prompt pyta dlaczego; grupy ref/out i boxing ścinały pełne wyjaśnienie.
Dwie pary: kopia całej wartości vs kopia referencji + typy.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-h-struktura-vs-klasa")
DIRECT = ("Struktura jest typem wartościowym (value type): przy przekazaniu do metody "
          "powstaje kopia całej struktury, więc zmiana pola działa na kopii. Klasa to typ "
          "referencyjny: kopiowana jest tylko referencja na ten sam obiekt, więc zmiana "
          "jest widoczna.")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_direct_przechodzi():
    assert _evaluate(TASK, DIRECT)[0] == 1.0


def test_polowa_semantyki_czesciowo():
    odp = "Struktura jest typem wartościowym: powstaje kopia całej struktury."
    assert _evaluate(TASK, odp)[0] == 0.5
