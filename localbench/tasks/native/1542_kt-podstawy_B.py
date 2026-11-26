"""kt-podstawy — Kotlin: lista, sortowanie, sumowanie (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

KOTLIN_MAIN = '''fun main() {
    val liczby = listOf(3, 8, 1, 6, 2)
    println(liczby.sorted().joinToString(","))
    println(liczby.sum())
}
'''

_T: list[Task] = [
    Task(key="kt-podstawy", domain="kotlin", kind="kotlin", difficulty=1,
             title="Kotlin: lista, sortowanie, sumowanie (banalne)",
             prompt=("Napisz w Kotlinie program, który dla listy `[3, 8, 1, 6, 2]` wypisze "
                     "dwie linie: elementy posortowane rosnąco, oddzielone przecinkami, "
                     "a potem ich sumę."),
             max_tokens=400,
             expected_stdout=["1,2,3,6,8", "20"],
             expect="1,2,3,6,8\n20",
             solution=KOTLIN_MAIN)
]


def fill() -> None:
    register(_T)
