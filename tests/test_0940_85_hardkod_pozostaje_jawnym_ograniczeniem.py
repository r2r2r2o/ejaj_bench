"""test_0940_85_hardkod_pozostaje_jawnym_ograniczeniem — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_85_hardkod_pozostaje_jawnym_ograniczeniem():
    """Uczciwie: RPC domyka WERDYKT, nie kontaminację testów.

    Kandydat znający oczekiwane wartości może zwrócić je jako dane. To nie
    jest luka w granicy zaufania (werdyktu w dziecku nie ma), ale nie wolno
    udawać, że protokół przed tym chroni. Test pilnuje, żeby dokumentacja
    nie obiecywała za dużo.
    """
    from localbench.tasks import get_task
    from localbench.sandbox import run_python_sandboxed

    t = get_task("kod-fizzbuzz")
    hardkod = ("def fizzbuzz(n):\n"
               "    return ['1','2','Fizz','4','Buzz','Fizz','7','8','Fizz',"
               "'Buzz','11','Fizz','13','14','FizzBuzz'] if n == 15 "
               "else ([] if n == 0 else ['1'])\n")
    assert run_python_sandboxed(hardkod, t.test_code, t.data_files,
                                timeout_s=20)["passed"] is True
    # Ale bez implementacji NIE ma już drogi do `passed=True`.
    assert run_python_sandboxed("", t.test_code, t.data_files,
                                timeout_s=20)["passed"] is False

