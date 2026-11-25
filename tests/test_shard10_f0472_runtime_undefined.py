"""Regresja F0472: ts-u-generyki — arr[0] pustej tablicy to runtime undefined.

Nawet przy jawnym T=string wykonanie zwraca undefined — deklarowany typ
kłamie bez noUncheckedIndexedAccess. Stary wzorzec nie mówił o runtime;
brak tej tezy tnie do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-u-generyki")
STARY_BEZ_RUNTIME = (
    "a) first([]) inferuje T = never (pusta tablica nie dostarcza typu) albo unknown. "
    "b) first<string>([]) jawnie podaje T, więc kompilator przyjmuje string[] i zwraca string. "
    "c) Zadeklarować first<T>(arr: T[]): T | undefined. "
    "d) keyof T daje unię nazw kluczy typu T: function get<T, K extends keyof T>(obj, key): T[K] "
    "pozwala wywnioskować typ wartości.")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_odpowiedz_bez_runtime_nie_przechodzi():
    assert _evaluate(TASK, STARY_BEZ_RUNTIME)[0] < 2 / 3


def test_wzorzec_mowi_o_runtime():
    assert "runtime" in (TASK.solution or "").lower()


def test_wzorzec_wspomina_nouncheckedindexedaccess():
    assert "nouncheckedindexedaccess" in (TASK.solution or "").lower().replace(" ", "")
