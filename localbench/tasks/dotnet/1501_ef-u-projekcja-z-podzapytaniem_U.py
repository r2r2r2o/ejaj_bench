"""ef-u-projekcja-z-podzapytaniem — EF Core: 1 zapytanie w kodzie, 5000 w logu (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ef-u-projekcja-z-podzapytaniem", domain="entityframework",
             difficulty=5, tags=["statyczna"],
             title="EF Core: 1 zapytanie w kodzie, 5000 w logu (U)",
             prompt=(
                 "Kod pobiera listę zamówień z `Select` do DTO, w którym jedno pole liczy "
                 "`z.Pozycje.Count()`. W SQL Profiler widać jedno zapytanie na listę i POTEM "
                 "5000 osobnych zapytań o liczbę pozycji. Zespół twierdzi, że „projekcja "
                 "powinna wszystko załatwić”. Wyjaśnij mechanizm i podaj poprawkę."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["n+1", "n + 1", "n plus jeden", "n+ 1"],
                 ["wyliczan", "wyliczan", "materializ", "w pamięci", "w pamieci", "klient"],
                 ["count()", "count", "podzapytani", "podzapytanie", "skorelowan"],
                 ["nie da się przetłumacz", "nie da sie przetlumacz", "nie tłumaczy", "nie tlumaczy",
                  "nie może przetłumacz", "nie moze przetlumacz", "func", "metod"],
                 ["asnotracking", "include", "grupow", "join", "złączeni", "zlaczeni", "agregacj"],
             ]),
             solution=(
                 "To N+1 ukryte w środku projekcji. `z.Pozycje.Count()` w LINQ-to-Objects "
                 "wygląda niewinnie, ale jeśli EF nie potrafi PRZETŁUMACZYĆ tego wyrażenia na "
                 "SQL — bo trafiło na metodę, której nie zna, albo na kolekcję już "
                 "ZMATERIALIZOWANĄ — to projekcja wykonuje się W PAMIĘCI (po stronie KLIENTA) i "
                 "wtedy każde `Count()` na nawigacji ładuje kolekcję osobnym zapytaniem: 1 "
                 "zapytanie na listę + N zapytań o liczby = N+1. Projekcja nie gwarantuje "
                 "tłumaczenia na SQL; gwarantuje je tylko to, że całe wyrażenie jest "
                 "obsługiwane przez providera. Poprawki: (1) wymusić tłumaczenie — użyć "
                 "`z.Pozycje.Count` bez nawiasów (właściwość, nie metoda) albo jawnego "
                 "ZŁĄCZENIA z GRUPOWANIEM i agregacją, żeby liczba przyszła jako kolumna w "
                 "jednym zapytaniu; (2) zamiast liczenia na nawigacji zrobić podzapytanie "
                 "skorelowane w `Select` (EF potrafi je przetłumaczyć na `(SELECT COUNT(*) ...)`); "
                 "(3) sprawdzić, czy nie ma `AsEnumerable`/`ToList` w środku łańcucha — one "
                 "kończą tłumaczenie; (4) używać `Include` tylko tam, gdzie naprawdę potrzebne, "
                 "i `AsNoTracking` do odczytu. Diagnostyka: włączyć logowanie SQL i policzyć "
                 "zapytania; N+1 zawsze wygląda jak jedna instrukcja w kodzie i tysiące w logu."
             ),
             expect="Count() w projekcji wykonuje się w pamięci → N+1. Tłumaczalne wyrażenie, "
                    "grupowanie/join albo skorelowane podzapytanie.")
]


def fill() -> None:
    register(_T)
