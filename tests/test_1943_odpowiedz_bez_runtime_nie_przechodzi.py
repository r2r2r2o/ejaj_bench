"""test_1943_odpowiedz_bez_runtime_nie_przechodzi — wyodrębnione z tests/test_shard10_f0472_runtime_undefined.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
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


def test_odpowiedz_bez_runtime_nie_przechodzi():
    assert _evaluate(TASK, STARY_BEZ_RUNTIME)[0] < 2 / 3

