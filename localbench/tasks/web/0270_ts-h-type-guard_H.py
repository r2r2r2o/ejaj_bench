"""ts-h-type-guard — TypeScript: zawężanie a type guard (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ts-h-type-guard", domain="typescript", difficulty=3, tags=["edge", "statyczna"],
             title="TypeScript: zawężanie a type guard (hard)",
             prompt=(
                 "Funkcja przyjmuje `string | number` i w gałęzi `if (typeof x === 'string')` "
                 "kompilator zna dokładny typ.\n"
                 "a) Jak nazywa się to zjawisko?\n"
                 "b) Dlaczego `if (x.length)` NIE daje tego efektu?\n"
                 "c) Co robi sygnatura `x is T` w funkcji sprawdzającej?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["narrowing", "zawęż", "zawez"],
                 ["narrowing", "zawężanie", "zawazanie"],
                 ["nie istnieje na", "nie ma właściwości", "nie ma wlasciwosci"],
                 ["predykat", "deklaruj", "zwraca boolean"],
             ]),
             solution=(
                 'a) To ZAWĘŻANIE TYPU (type narrowing) — kompilator analizuje warunek '
                 'i w gałęzi zna dokładniejszy typ.\n'
                 'b) `x.length` nie istnieje na `number`, więc dostęp jest błędem '
                 'kompilacji — a TypeScript nie zawęża na podstawie dostępu do '
                 'nieistniejącej właściwości.\n'
                 'c) Predykat typu `function isString(x: unknown): x is string` mówi '
                 'kompilatorowi: „jeśli zwróci true, to x jest stringiem” — pozwala '
                 'zawęzić typ w funkcji użytkownika.'
             ),
             expect="Narrowing; typeof guard; `x is T` deklaruje zawężenie.")
]


def fill() -> None:
    register(_T)
