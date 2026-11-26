"""ts-v-never-wyczerpanie — TypeScript: never i wyczerpujące sprawdzenie (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='ts-v-never-wyczerpanie', domain='typescript',
             difficulty=4,
             tags=[],
             title='TypeScript: never i wyczerpujące sprawdzenie (V)',
             prompt='Funkcja ma obsłużyć trzy warianty unii, a po dodaniu czwartego wariantu kompilator milczy i program wpada w gałąź domyślną. Jak wymusić błąd kompilacji przy nieobsłużonym wariancie?',
             max_tokens=950,
             evaluator=must_have([
                 ['never'],
                 ['wyczerp', 'exhaustive', 'wszystkie przypadki', 'wszystkie warianty'],
                 ['przypisz', 'przypisanie', 'koniec switch'],
                 ['zawęża się', 'zawężanie', 'zawęż', 'trybie strict'],
             ]),
             solution='Wzorzec: w gałęzi default (albo na końcu łańcucha if) przypisz wartość do zmiennej typu NEVER. Dopóki wszystkie WARIANTY unii są obsłużone, typ zawęża się do never i przypisanie jest poprawne; po dodaniu nowego wariantu typem staje się ten wariant, a przypisanie do never daje BŁĄD KOMPILACJI. To WYCZERPUJĄCE (exhaustive) sprawdzenie wymuszone przez KOMPILATOR, a nie przez konwencję czy test. Wymaga włączonego trybu strict (dokładnie strictNullChecks), bo bez niego zawężanie typów jest zbyt luźne. Ten sam trik działa z `switch` po typie znacznikowym (discriminated union).',
             expect='Wzorzec: w gałęzi default (albo na końcu łańcucha if) przypisz wartość do zmiennej typu NEVER.')
]


def fill() -> None:
    register(_T)
