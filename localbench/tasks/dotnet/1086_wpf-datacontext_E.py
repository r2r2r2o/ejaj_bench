"""wpf-datacontext — WPF: DataContext i dziedziczenie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="wpf-datacontext", domain="wpf", difficulty=2, tags=STATIC,
             title="WPF: DataContext i dziedziczenie",
             prompt=("Czym jest `DataContext` w WPF i dlaczego jest dziedziczony przez drzewo "
                     "wizualne? Jak ustawić go na oknie?"),
             max_tokens=700,
             evaluator=must_have([["datacontext"], ["dziedzicz", "inherit", "drzewo", "tree"],
                                  ["this", "= ", "okno", "window"]]),
             expect="`DataContext` to źródło danych dla bindingów; jest dziedziczony w dół drzewa "
                    "wizualnego, więc ustawiony na oknie działa w dzieciach. Np. "
                    "`this.DataContext = new MainViewModel();` w konstruktorze okna.")
]


def fill() -> None:
    register(_T)
