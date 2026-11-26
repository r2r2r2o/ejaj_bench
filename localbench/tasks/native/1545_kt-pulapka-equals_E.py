"""kt-pulapka-equals — Kotlin: pułapka == vs === na napisach

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="kt-pulapka-equals", domain="kotlin", kind="kotlin", difficulty=2,
             tags=["edge"],
             title="Kotlin: pułapka == vs === na napisach",
             prompt=("Napisz program, który utworzy dwa napisy o tej samej treści (`val a = \"abc\"`, "
                     "`val b = String(charArrayOf('a','b','c')`), a następnie wypisze trzy linie: "
                     "wynik `a == b`, wynik `a === b` i długość `a`."),
             max_tokens=450,
             expected_stdout=["true", "false", "3"],
             expect="true\nfalse\n3",
             solution='''fun main() {
    val a = "abc"
    val b = String(charArrayOf('a', 'b', 'c'))
    println(a == b)
    println(a === b)
    println(a.length)
}''')
]


def fill() -> None:
    register(_T)
