"""typescript-h-readonly-a-stale — TypeScript: readonly nie chroni danych (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='typescript-h-readonly-a-stale', domain='typescript', difficulty=3, tags=["edge"],
             title='TypeScript: readonly nie chroni danych (H)',
             prompt='Pole readonly items: string[] w interfejsie nie powstrzymało zmiany zawartości tablicy. Dlaczego i co daje realną ochronę?',
             max_tokens=900,
             evaluator=must_have([
                 ['readonly array', 'readonlyarray', 'tylko do odczytu', 'readonly nie'],
                 ['mutowaln', 'mutabiln', 'referencj', 'wskazuj'],
                 ['push', 'splice', 'sort', 'element'],
                 ['kopi', 'skopiow', 'klon', 'nową tablic', 'nowa tablic'],
             ]),
             solution='„readonly items: string[]” chroni WYŁĄCZNIE przypisanie pola (nie podmienisz referencji na inną tablicę), ale tablica pod tą referencją pozostaje MUTOWALNA: push, splice, sort i przypisanie po indeksie działają normalnie. Realną ochronę daje typ „readonly string[]” (alias ReadOnlyArray<string>), który nie ma metod mutujących i jest sprawdzany już przez kompilator; jeśli potrzebujesz niezmienności także w czasie wykonania, użyj Object.freeze (płytko!) albo nowej tablicy zamiast modyfikacji w miejscu. Reguła: przy przekazywaniu danych do funkcji przyjmuj „readonly T[]”, a przy zwracaniu KOPIUJ — [...items] — żeby nikt nie zmienił wewnętrznego stanu obiektu przez otrzymaną REFERENCJĘ.',
             expect='readonly blokuje tylko podmianę referencji; tablica dalej jest mutowalna (push/splice). Ochrona: readonly T[] + kopiowanie przy zwrocie.')
]


def fill() -> None:
    register(_T)
