"""js-moduly — JS: import/export

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="js-moduly", domain="javascript", difficulty=2, lang="pl", title="JS: import/export",
         prompt=("Czym różni się `export default` od `export const`? Podaj po jednym przykładzie importu "
                 "i wyjaśnij, dlaczego default utrudnia refaktor (nazwa dowolna)."),
         max_tokens=1000,
         evaluator=kw([("default", ["export default", "domyśln"]),
                       ("named", ["named", "eksport nazwany", "nazwany eksport", "{ foo }", "export const"]),
                       ("import", ["import"]), ("refaktor", ["refaktor", "dowolną nazw", "dowolna nazw", "inna nazw"])]),
         expect="`export default` eksportuje jedną wartość importowaną pod dowolną nazwą (`import X from './m'`); "
                "`export const foo` to eksport nazwany (`import { foo }`). Default utrudnia wyszukiwanie i refaktor, "
                "bo nazwa w importach nie musi odpowiadać definicji.")
]


def fill() -> None:
    if not _T[0].solution:
        _T[0].solution = "`export default` eksportuje jedną wartość importowaną pod dowolną nazwą (`import X from './m'`); `export const foo` to eksport nazwany (`import { foo }`). Default utrudnia wyszukiwanie i refaktor, bo nazwa w importach nie musi odpowiadać definicji."
    register(_T)
