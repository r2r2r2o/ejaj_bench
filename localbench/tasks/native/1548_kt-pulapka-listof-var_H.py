"""kt-pulapka-listof-var — Kotlin: pułapka mutowalności listy

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="kt-pulapka-listof-var", domain="kotlin", kind="kotlin", difficulty=3,
             tags=["edge", "struktury"],
             title="Kotlin: pułapka mutowalności listy",
             prompt=("Napisz program: `val a = mutableListOf(1, 2, 3)`, `val b = a`, "
                     "`b.add(4)`. Wypisz `a.size`, potem `a == b`, potem zawartość `a` "
                     "oddzieloną przecinkami. Wyjaśnij w komentarzu, dlaczego tak jest."),
             max_tokens=1150,
             expected_stdout=["4", "true", "1,2,3,4"],
             expect="4\ntrue\n1,2,3,4",
             solution='''fun main() {
    val a = mutableListOf(1, 2, 3)
    val b = a          // ta sama instancja, nie kopia
    b.add(4)
    println(a.size)    // 4, bo a i b to ten sam obiekt
    println(a == b)
    println(a.joinToString(","))
}''')
]


def fill() -> None:
    register(_T)
