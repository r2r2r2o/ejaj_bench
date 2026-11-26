"""yaml-pulapka-tabulatory — YAML: pułapka tabulatorów i skalarów logicznych

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-pulapka-tabulatory", domain="yaml", kind="text", difficulty=2,
             tags=["statyczna", "edge"],
             title="YAML: pułapka tabulatorów i skalarów logicznych",
             prompt=("Plik YAML pada z błędem parsowania, a w edytorze wcięcia „wyglądają dobrze”. "
                     "Podaj dwie najczęstsze przyczyny związane z wcięciami i wyjaśnij, dlaczego "
                     "`wersja: 1.0` bywa odczytywane jako liczba, a nie tekst."),
             max_tokens=800,
             evaluator=must_have([
                 ['tabulator', 'tab'],
                 ['spacji', 'liczba spacji', 'niespójn', 'niespojn'],
                 ['float', 'liczbą zmiennoprzecinkow', 'traci końcowe zero', 'traci koncowe zero'],
                 ['cudzysłow', 'cudzyslow', 'quote', 'string'],
             ]),
             expect="YAML nie pozwala na tabulatory w wcięciach (tylko spacje), a wcięcie musi być "
                    "spójne w obrębie bloku. `1.0` bez cudzysłowów jest parsowane jako liczba "
                    "zmiennoprzecinkowa; żeby mieć tekst, trzeba `\"1.0\"`.",
             solution="Tabulatory są zabronione w wcięciach — parser zgłasza błąd lub liczy wcięcie "
                      "inaczej niż edytor. Drugie: niespójna liczba spacji w rodzeństwie kluczy. "
                      "`1.0` jest liczbą float, więc jako wersja traci końcowe zero; tekst wymaga cudzysłowów.")
]


def fill() -> None:
    register(_T)
