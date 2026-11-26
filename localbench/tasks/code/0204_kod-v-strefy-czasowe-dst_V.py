"""kod-v-strefy-czasowe-dst — Kod: czas letni gubi godzinę (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='kod-v-strefy-czasowe-dst', domain='kod',
             difficulty=4,
             tags=[],
             title='Kod: czas letni gubi godzinę (V)',
             prompt='Aplikacja liczy termin ważności jako „data utworzenia + 30 dni” w czasie lokalnym. Dwa razy w roku terminy przesuwają się o godzinę, a raz zdarza się termin o dzień wcześniej. Co jest przyczyną i jak liczyć poprawnie?',
             max_tokens=950,
             evaluator=must_have([
                 ['czas letni', 'czasu letniego', 'dst', 'przejście na czas', 'przejscie na czas'],
                 ['utc', 'unix', 'epoch', 'znacznik czasu'],
                 ['stref', 'strefa', 'timezone', 'strefie'],
                 ['dzień', 'dzien', 'doba', 'dobę', 'dobe', '24 godzin', 'dni kalendarzow', '720 godzin'],
             ]),
             solution='Najpierw ustal semantykę terminu: 30 dni kalendarzowych w nazwanej strefie albo dokładnie 30 × 24 godzin. Przy kalendarzowych dniach zachowaj lokalną godzinę i określ reguły dla czasu nieistniejącego lub powtórzonego przy zmianie DST/czasu letniego. Przy czasie upływu dodaj 720 godzin do instant w UTC, a potem wyświetl w strefie. Różnica godziny może wynikać z DST; przesunięcie o dzień wymaga osobnej diagnozy kodu i konwersji, nie wynika automatycznie z DST.',
             expect='Ustal dni kalendarzowe w strefie albo 720 godzin w UTC; DST i błędy konwersji sprawdź osobno.')
]


def fill() -> None:
    register(_T)
