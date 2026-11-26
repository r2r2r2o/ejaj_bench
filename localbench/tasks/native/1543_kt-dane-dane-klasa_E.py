"""kt-dane-dane-klasa — Kotlin: data class i filtrowanie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="kt-dane-dane-klasa", domain="kotlin", kind="kotlin", difficulty=2,
             title="Kotlin: data class i filtrowanie",
             prompt=("Napisz program w Kotlinie: `data class Produkt(val nazwa: String, val cena: Double)`, "
                     "lista trzech produktów (chleb 4.5, maslo 7.25, mleko 3.0). Wypisz nazwy tych, "
                     "których cena jest większa niż 4.0 — jedna linia, oddzielone przecinkami, "
                     "w kolejności z listy."),
             max_tokens=450,
             expected_stdout=["chleb,maslo"],
             expect="chleb,maslo",
             solution='''data class Produkt(val nazwa: String, val cena: Double)

fun main() {
    val produkty = listOf(
        Produkt("chleb", 4.5),
        Produkt("maslo", 7.25),
        Produkt("mleko", 3.0)
    )
    println(produkty.filter { it.cena > 4.0 }.joinToString(",") { it.nazwa })
}''')
]


def fill() -> None:
    register(_T)
