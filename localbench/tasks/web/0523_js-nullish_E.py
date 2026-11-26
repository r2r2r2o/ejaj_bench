"""js-nullish — JS: ?? vs ||

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="js-nullish", domain="javascript", difficulty=2, lang="pl", title="JS: ?? vs ||",
         prompt=("Czym różni się `a ?? b` od `a || b`? Podaj przykład, gdy wynik jest różny, i wyjaśnij jedną linią."),
         max_tokens=350,
         evaluator=kw([("?? tylko null/undefined", ["null", "undefined", "nullish"]),
                       ("|| falsy", ["falsy", "pusty string", "false", "nan"]),
                       ("0 vs ??", ["0 ??", "0 ||", "zwraca 0", "0 zamiast", "traktuje 0", "0 jako"]),
                       ("przykład", ["0 ?? 5", "0 || 5", "zamiast", "przykład", "np."])]),
         expect="`??` zwraca prawą stronę tylko gdy lewa to null/undefined. `||` także dla 0, '', false, NaN — "
                "więc `0 ?? 5` da 0, a `0 || 5` da 5.")
]


def fill() -> None:
    if not _T[0].solution:
        _T[0].solution = "`??` zwraca prawą stronę tylko gdy lewa to null/undefined. `||` także dla 0, '', false, NaN — więc `0 ?? 5` da 0, a `0 || 5` da 5."
    register(_T)
