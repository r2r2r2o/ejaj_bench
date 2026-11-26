"""nh-pulapka-session-lifecycle — NHibernate: pułapka długiej sesji i LazyInitializationException

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nh-pulapka-session-lifecycle", domain="nhibernate", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="NHibernate: pułapka długiej sesji i LazyInitializationException",
             prompt=("Po zakończeniu jednostki pracy odwołanie do kolekcji encji rzuca wyjątek "
                     "związany z leniwym ładowaniem. Wyjaśnij mechanizm, który do tego prowadzi, "
                     "i podaj dwa poprawne rozwiązania: jedno oparte na zasięgu sesji, drugie na "
                     "wcześniejszym pobraniu danych."),
             max_tokens=1000,
             evaluator=must_have([
                 [["lazyinitialization", "lazy initialization", "leniw"]],
                 [["zamkni", "dispose", "poza sesj", "brak sesji", "zamkniet"]],
                 [["dto", "projekcj", "select", "eager", "fetch", "join"]],
                 [["request", "scope", "jedna sesj", "sesja na"]],
             ]),
             expect="Kolekcja jest leniwa — do dociągnięcia potrzebuje otwartej sesji. Po zamknięciu "
                    "sesji proxy nie ma skąd pobrać danych. Rozwiązania: jedna sesja na żądanie HTTP "
                    "(open session in view / scope), albo projekcja do DTO lub Fetch/JoinFetch, "
                    "zanim sesja zostanie zamknięta.",
             solution="LazyInitializationException to leniwe proxy bez sesji: po zamknięciu nie ma "
                      "skąd dociągnąć kolekcji. "
                      "Poprawnie: sesja na czas żądania (scope) albo wcześniejsza projekcja do DTO / "
                      "Fetch z JoinFetch — dane pobrane, zanim sesja się zamknie.")
]


def fill() -> None:
    register(_T)
