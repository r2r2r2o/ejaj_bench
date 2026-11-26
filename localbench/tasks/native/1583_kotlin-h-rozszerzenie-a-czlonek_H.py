"""kotlin-h-rozszerzenie-a-czlonek — Kotlin: funkcja rozszerzająca a metoda klasy (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='kotlin-h-rozszerzenie-a-czlonek', domain='kotlin', difficulty=3, tags=["edge"],
             title='Kotlin: funkcja rozszerzająca a metoda klasy (H)',
             prompt='Funkcja rozszerzająca fun String.rozszerz() nie jest wywoływana, bo klasa ma własną metodę o tej nazwie. Jaki mechanizm decyduje o wyborze i jak to działa przy rzutowaniu?',
             max_tokens=900,
             evaluator=must_have([
                 ['statyczn', 'statycznie', 'w czasie kompilacji', 'kompilacj'],
                 ['czlon', 'człon', 'metoda klasy', 'wygrywa'],
                 ['dynamiczn', 'wirtualn'],
                 ['nie da się ich przesłonić', 'nie da sie ich przeslonic', 'interfejsu', 'metodami domyślnymi'],
             ]),
             solution='Funkcje rozszerzające są ROZWIĄZYWANE STATYCZNIE: kompilator wybiera je na podstawie typu ZMIENNEJ, a nie obiektu w czasie wykonania. Jeśli klasa ma CZŁONEK o tej samej nazwie i zgodnej sygnaturze, CZŁONEK zawsze WYGRYWA — rozszerzenie jest wtedy cieniem i nigdy się nie wywoła. Co więcej, rozszerzenia nie są metodami wirtualnymi: nie da się ich przesłonić, a przy rzutowaniu zmiennej na inny typ wywoła się INNE rozszerzenie (albo żadne), mimo że obiekt jest ten sam. To różni je od interfejsów z metodami domyślnymi. Praktyka: nie nazywaj rozszerzeń tak samo jak istniejących członków; jeśli potrzebujesz polimorfizmu, użyj INTERFEJSU, a nie rozszerzenia. Uwaga na Any. — rozszerzenie na Any nie zadziała na wartościach nullowalnych bez Any?.',
             expect='Rozszerzenia są statyczne i przegrywają z metodą klasy o tej samej nazwie; nie są wirtualne, więc rzutowanie zmienia wybór. Do polimorfizmu użyj interfejsu.')
]


def fill() -> None:
    register(_T)
