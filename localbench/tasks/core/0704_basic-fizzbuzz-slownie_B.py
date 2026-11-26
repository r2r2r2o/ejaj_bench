"""basic-fizzbuzz-slownie — Programowanie: FizzBuzz słownie

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-fizzbuzz-slownie", domain="programowanie", difficulty=1, lang="pl", title="Programowanie: FizzBuzz słownie",
         prompt=("Czym jest FizzBuzz i jaka liczba zastępowana jest słowem `Fizz`? Dwa zdania."),
         max_tokens=250, evaluator=kw([("podzielność 3", ["przez 3", "trzy", "wielokrotność 3", "wielokrotnosci 3"]),
                                       ("podzielność 5", ["przez 5", "pięć", "piec", "pię", "wielokrotność 5"]),
                                       ("15", ["15", "obydw", "oba", "fizzbuzz"])]),
         expect="FizzBuzz to zadanie: dla liczb podzielnych przez 3 wypisz Fizz, dla podzielnych przez 5 wypisz Buzz, "
                "a dla podzielnych i przez 3, i przez 5 (czyli przez 15) wypisz FizzBuzz. Słowo Fizz zastępuje "
                "liczby podzielne przez 3.")
]


def fill() -> None:
    register(_T)
