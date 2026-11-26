"""vb-h-stringbuilder — VB.NET: sklejanie napisów w pętli

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-h-stringbuilder", domain="vbnet", difficulty=3, tags=["edge", "statyczna"],
             title="VB.NET: sklejanie napisów w pętli",
             prompt=(
                 "Metoda dokleja pięćdziesiąt tysięcy krótkich napisów operatorem `&`. Wyjaśnij, "
                 "dlaczego to wolne, i podaj poprawkę."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["stringbuilder"],
                 ["nowy napis", "alokacj", "kopiowan", "niezmienn"],
                 ["append", "dołącz"],
                 ["kwadratow", "o(n^2)", "złożonoś"],
             ]),
             solution=(
                 "Napis w .NET jest NIEZMIENNY, więc każde `&` tworzy NOWY NAPIS i kopiuje całą "
                 "dotychczasową treść — n-ta iteracja kopiuje n znaków, co sumarycznie daje "
                 "złożoność KWADRATOWĄ i lawinę ALOKACJI obciążających GC. Poprawka: "
                 "`StringBuilder` z metodą `APPEND` i jednym `ToString()` na końcu — bufor rośnie "
                 "amortyzowanie, a kopia powstaje raz. Jeśli z góry znasz przybliżony rozmiar, podaj "
                 "pojemność w konstruktorze."
             ),
             expect="Napis niezmienny, więc O(n^2); StringBuilder.Append.")
]


def fill() -> None:
    register(_T)
