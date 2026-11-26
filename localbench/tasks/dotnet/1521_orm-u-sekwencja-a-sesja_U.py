"""orm-u-sekwencja-a-sesja — ORM: encja w dwóch sesjach i konflikt zapisu (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='orm-u-sekwencja-a-sesja', domain='orm',
             difficulty=5,
             tags=['statyczna'],
             title='ORM: encja w dwóch sesjach i konflikt zapisu (U)',
             prompt='Dwie sesje pobierają tę samą encję, obie ją zmieniają, druga zapisuje i nadpisuje zmiany pierwszej bez ostrzeżenia. Jak wykryć konflikt i jaki mechanizm go rozwiązuje?',
             max_tokens=1100,
             evaluator=must_have([
                 ['blokada optymistyczna', 'pole wersji', 'znacznik czasu'],
                 ['lost update', 'utraconej aktualizacji', 'współbieżności', 'wspolbieznosci'],
                 ['ostatni zapis wygrywa', 'po cichu', 'nadpisać'],
                 ['ponowić operację', 'ponowic operacje', 'scalić', 'scalic'],
             ]),
             solution='To problem utraconej aktualizacji (LOST UPDATE). Rozwiązaniem jest blokada OPTYMISTYCZNA: do encjI dodaje się pole WERSJI (albo znacznik czasu), a przy zapisie ORM sprawdza, czy wersja w bazie się nie zmieniła — jeśli się zmieniła, zgłasza WYJĄTEK (konflikt współbieżności) zamiast po cichu NADPISAĆ. Aplikacja ma wtedy trzy wyjścia: pokazać użytkownikowi KONFLIKT, PONOWIĆ operację na świeżych danych albo scalić zmiany. Alternatywa to blokada pesymistyczna (zajęcie wiersza na czas transakcji), ale ogranicza współbieżność. Zasada: bez kontroli wersji ostatni zapis wygrywa po cichu, a to jest błąd danych, nie tylko problem interfejsu.')
]


def fill() -> None:
    register(_T)
