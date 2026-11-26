"""rozum-v-wytarta-liczba — Rozumowanie: wytarta liczba z tablicy (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='rozum-v-wytarta-liczba', domain='rozumowanie',
             difficulty=4,
             tags=[],
             title='Rozumowanie: wytarta liczba z tablicy (V)',
             prompt='Na tablicy wypisano liczby od 1 do 100, po czym jedną liczbę wytarto. Suma pozostałych wynosi 5047. Którą liczbę wytarto i jak to policzyć?',
             max_tokens=950,
             evaluator=must_have([
                 ['5050'],
                 ['5050 - 5047', '5050 − 5047', 'wynosi 3', 'daje 3', 'równe 3', 'rowne 3'],
                 ['odejm', 'różnic', 'roznica', 'różnica'],
                 ['trzy', 'liczba 3', 'była to 3', 'byla to 3'],
             ]),
             solution='Suma liczb od 1 do 100 to 5050 — ze wzoru n(n+1)/2 dla n = 100. Skoro po wytarciu zostało 5047, to brakująca liczba wynosi 5050 - 5047 = 3. Metoda działa, bo suma całości jest znana z góry: wystarczy ODEJMOWAĆ sumę reszty od sumy pełnej, a nie zgadywać. Odpowiedź: wytarto liczbę trzy. Uwaga na wariant trudniejszy: gdyby suma reszty była większa od 5050, założenie byłoby sprzeczne i trzeba by sprawdzić, czy na tablicy na pewno były liczby 1–100.',
             expect='Suma liczb od 1 do 100 to 5050 — ze wzoru n(n+1)/2 dla n = 100.')
]


def fill() -> None:
    register(_T)
