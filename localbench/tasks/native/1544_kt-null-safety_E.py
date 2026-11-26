"""kt-null-safety — Kotlin: null safety i Elvis

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="kt-null-safety", domain="kotlin", kind="kotlin", difficulty=2,
             title="Kotlin: null safety i Elvis",
             prompt=("Napisz program, który dla `val a: String? = null` oraz `val b: String? = \"kot\"` "
                     "wypisze dwie linie: długość `a` z użyciem bezpiecznego wywołania i wartością "
                     "zastępczą `-1`, potem długość `b` (bez wartości zastępczej, ale z typem nie-null)."),
             max_tokens=700,
             expected_stdout=["-1", "3"],
             expect="-1\n3",
             solution='''fun main() {
    val a: String? = null
    val b: String? = "kot"
    println(a?.length ?: -1)
    println(requireNotNull(b).length)
}''')
]


def fill() -> None:
    register(_T)
