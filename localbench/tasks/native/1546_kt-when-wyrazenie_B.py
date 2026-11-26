"""kt-when-wyrazenie — Kotlin: when jako wyrażenie

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="kt-when-wyrazenie", domain="kotlin", kind="kotlin", difficulty=1,
             title="Kotlin: when jako wyrażenie",
             prompt=("Napisz program z funkcją `ocena(punkty: Int): String`, która zwraca "
                     "`\"celujacy\"` dla >= 90, `\"dobry\"` dla >= 70, `\"dostateczny\"` dla >= 50, "
                     "inaczej `\"ndst\"`. Wypisz wynik dla 95 i 60, każdy w osobnej linii."),
             max_tokens=450,
             expected_stdout=["celujacy", "dostateczny"],
             kotlin_test_code='''object __LocalbenchOcenaProbe {
    @JvmStatic fun main(args: Array<String>) {
        for (n in listOf(-1, 0, 49, 50, 51, 69, 70, 71, 89, 90, 91, 100)) {
            println(ocena(n))
        }
    }
}''',
             expect="celujacy\ndostateczny",
             solution='''fun ocena(punkty: Int): String = when {
    punkty >= 90 -> "celujacy"
    punkty >= 70 -> "dobry"
    punkty >= 50 -> "dostateczny"
    else -> "ndst"
}

fun main() {
    println(ocena(95))
    println(ocena(60))
}''')
]


def fill() -> None:
    register(_T)
