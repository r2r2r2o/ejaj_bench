"""dane-u-kpi-nie-monotoniczne — Dane: wskaźnik liczony na dwóch różnych mianownikach (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='dane-u-kpi-nie-monotoniczne', domain='dane',
             difficulty=5,
             tags=[],
             title='Dane: wskaźnik liczony na dwóch różnych mianownikach (U)',
             prompt='Wskaźnik konwersji liczony jako „zamówienia / wejścia” spadł, choć liczba zamówień wzrosła. Jak to możliwe i jak sprawdzić, czy to prawdziwy spadek?',
             max_tokens=1100,
             evaluator=must_have([
                 ['mianownik', 'mianowniku', 'denominator'],
                 ['wejść', 'wejsc', 'wejścia', 'wejscia', 'ruch'],
                 ['kampanii', 'intencji zakupu', 'sprowadza dużo osób', 'sprowadza duzo osob'],
                 ['segment', 'kohort', 'rozbij', 'grupy', 'źródł', 'zrodl'],
             ]),
             solution='Wskaźnik to iloraz, więc spada, gdy MIANOWNIK rośnie proporcjonalnie szybciej niż licznik. Skoro liczba WEJŚĆ wzrosła mocniej niż zamówień, iloraz spada, mimo że wartości bezwzględne rosną. To nie błąd, tylko skutek zmiany ruchu — często po kampanii, która sprowadza dużo osób o niższej intencji zakupu. Sprawdzenie: rozbić wskaźnik na SEGMENTY albo KOHORTY (źródło ruchu, urządzenie, nowi vs powracający) i policzyć go w każdej grupie osobno. Jeśli w każdej grupie wskaźnik jest stabilny, a całość spadła, to efekt mieszania (Simpson) — zmienił się skład ruchu, nie skuteczność. Decyzja powinna opierać się na porównaniu grup, a nie na zagregowanej liczbie.')
]


def fill() -> None:
    register(_T)
