"""kt-mapa-grupowanie — Kotlin: groupBy i liczenie

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="kt-mapa-grupowanie", domain="kotlin", kind="kotlin", difficulty=3,
             title="Kotlin: groupBy i liczenie",
             prompt=("Masz listę słów: `[\"ala\", \"kot\", \"ala\", \"pies\", \"kot\", \"ala\"]`. "
                     "Wypisz pary `slowo=liczba` posortowane malejąco po liczbie, a przy równej "
                     "liczbie rosnąco po słowie — jedna linia, oddzielona spacjami."),
             max_tokens=500,
             expected_stdout=["ala=3 kot=2 pies=1"],
             expect="ala=3 kot=2 pies=1",
             solution='''fun main() {
    val slowa = listOf("ala", "kot", "ala", "pies", "kot", "ala")
    val wynik = slowa.groupingBy { it }.eachCount()
        .entries
        .sortedWith(compareByDescending<Map.Entry<String, Int>> { it.value }.thenBy { it.key })
        .joinToString(" ") { "${it.key}=${it.value}" }
    println(wynik)
}''')
]


def fill() -> None:
    register(_T)
