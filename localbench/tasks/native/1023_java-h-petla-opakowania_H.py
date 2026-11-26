"""java-h-petla-opakowania — Java: suma w pętli liczy się minutami

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="java-h-petla-opakowania", domain="java", difficulty=3,
             tags=["edge"],
             title="Java: suma w pętli liczy się minutami",
             prompt=(
                 "Pętla sumująca milion liczb działa setki razy dłużej, niż wynika z liczby "
                 "iteracji, a ta sama pętla z innym typem zmiennej jest natychmiastowa. "
                 "Wyjaśnij różnicę i kiedy warto ją uwzględnić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["opakowan", "wrapper", "obiekt", "pudełk", "pudelk", "boxing", "box"],
                 ["typ prosty", "prymityw", "int", "long", "wartośc na stosie"],
                 ["alokacj", "tworzy obiekt", "nowy obiekt", "sterta", "garbage", "odśmiec", "odsmiec"],
                 ["pamięc podręczn", "pamiec podreczn", "cache", "bufor", "przydział", "przydzial", "zakres"],
             ]),
             solution=(
                 "Różnica to OPAKOWANIE: typ obiektowy przy każdej operacji tworzy NOWY OBIEKT "
                 "na STERCIE (albo wypożycza go z PAMIĘCI PODRĘCZNEJ dla małych zakresów), więc "
                 "pętla mnoży ALOKACJE i pracę ODŚMIECACZA. Typ PROSTY trzyma WARTOŚĆ bezpośrednio "
                 "na stosie i nie alokuje nic. Wniosek: w gorących pętlach i dużych kolekcjach "
                 "liczbowych używać typów prostych albo strumieni po typach prostych; opakowania "
                 "zostawić tam, gdzie potrzebna jest wartość pusta (brak wartości) albo API tego "
                 "wymaga. Uwaga: dla małych liczb pamięć podręczna opakowań maskuje problem w "
                 "mikrobenchmarku."
             ),
             expect="Opakowanie alokuje obiekt przy każdej operacji; typ prosty trzyma wartość na stosie.")
]


def fill() -> None:
    register(_T)
