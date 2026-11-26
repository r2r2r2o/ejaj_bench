"""javascript-h-trojka-i-falsy — JavaScript: falsy a porównanie (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='javascript-h-trojka-i-falsy', domain='javascript', difficulty=3, tags=["edge"],
             title='JavaScript: falsy a porównanie (H)',
             prompt='if (tablica.length) działa, ale if (liczba) już nie. Gdzie jest granica i jak napisać warunek, który nie zależy od przypadków?',
             max_tokens=900,
             evaluator=must_have([
                 ['falsy', 'fałszem', 'falszem'],
                 ['0', 'zero', 'pusty napis', 'nan', 'undefined'],
                 ['===', 'jawne', 'explicit', 'porownuj'],
                 ['typeof', 'array.isarray', 'number.isnan', 'sprawdz typ', 'sprawdź typ'],
             ]),
             solution='Wartości FALSY w JavaScript to dokładnie: false, 0, -0, 0n, "", null, undefined i NaN. Pusta tablica [] jest PRAWDZIWA (obiekt!), dlatego if (tablica.length) sprawdza LICZBĘ elementów, a nie samą tablicę. if (liczba) wywala się na poprawnym zerze — dokładnie jak w Pythonie. Naprawa: porównuj JAWNIE (liczba !== null && liczba !== undefined, tablica.length > 0), używaj === zamiast == (bo 0 == "" i null == undefined dają true), a gdy zmienna może być różnego typu, sprawdź TYP (typeof x === "number" i Number.isNaN(x)). Do sprawdzania tablicy służy Array.isArray, nie typeof (zwraca "object"). Jeśli chcesz „domyślnej wartości przy braku”, użyj ?? (nullish), a nie || — bo || podmienia także poprawne 0 i pusty napis.',
             expect='Falsy to false, 0, -0, 0n, "", null, undefined, NaN — pusta tablica jest prawdziwa. Porównuj jawnie (===, .length > 0, ?? zamiast ||).')
]


def fill() -> None:
    register(_T)
