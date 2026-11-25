"""Regresja F0515: cs-v-record-vs-klasa — równość płytka dla tablic.

Identyczne dane w osobnych wpisach to array-member equality, nie mutacja
klucza. Absolut „wszystkich pól" zbijany do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-v-record-vs-klasa")
ARRAY = ("Record ma równość wartościową (strukturalną) — Equals i GetHashCode liczą się "
         "z zawartości pól. Ale dla pól tablicowych równość jest płytka: dwie identyczne "
         "tablice to różne referencje, więc identyczne dane dają różne hashe i osobne "
         "wpisy w słowniku.")
OLD = ("Record ma wartościową strukturalną równość — Equals i GetHashCode liczą się "
       "z zawartości wszystkich pól. W słowniku to zwykle pożądane, ale mutowalny klucz "
       "psuje hash, więc rekordy robi się niemutowalne (init, with).")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_array_member_przechodzi():
    assert _evaluate(TASK, ARRAY)[0] == 1.0


def test_stary_absolut_nie_przechodzi():
    assert _evaluate(TASK, OLD)[0] < 2 / 3
