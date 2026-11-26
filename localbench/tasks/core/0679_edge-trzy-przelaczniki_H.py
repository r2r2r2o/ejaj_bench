"""edge-trzy-przelaczniki — Zagadka: trzy przełączniki

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="edge-trzy-przelaczniki", domain="logika", difficulty=3, lang="pl", tags=["edge"],
         title="Zagadka: trzy przełączniki",
         prompt=("Jesteś w pokoju z 3 przełącznikami (jeden działa). Za ścianą jest pokój z żarówką. Możesz wejść "
                 "do drugiego pokoju tylko raz. Jak ustalić, który przełącznik włącza żarówkę? "
                 "Podaj plan w 3 krokach."),
         max_tokens=400,
         evaluator=kw([("włącz pierwszy", ["włącz", "wlacz", "pierwszy przełącznik", "pierwszy przelacznik"]),
                       ("czekaj/nagrzej", ["czekaj", "minut", "chwil", "nagrzej", "ciepł", "ciepl"]),
                       ("wyłącz i włącz drugi", ["wyłącz", "wylacz", "ofi", "drugi"]),
                       ("dotknij", ["dotkn", "temperatur", "ciepła", "ciepla", "ciepło", "cieplo"])]),
         expect="1) Włącz pierwszy na kilka minut; 2) wyłącz go i włącz drugi; 3) wejdź: świeci się → drugi; "
                "nie świeci, ale ciepła → pierwszy; zimna → trzeci.")
]


def fill() -> None:
    register(_T)
