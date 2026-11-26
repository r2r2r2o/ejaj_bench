"""macierze-h-sluch-wierszy — Macierze: ślad a wyznacznik (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='macierze-h-sluch-wierszy', domain='macierze', difficulty=3, tags=["edge"],
             title='Macierze: ślad a wyznacznik (H)',
             prompt='Dwie macierze 2×2 mają ten sam wyznacznik i ten sam ślad, a mimo to są różne. Co odróżnia je wymiarowo i ile stopni swobody ma macierz 2×2?',
             max_tokens=900,
             evaluator=must_have([
                 ['wielomian charakterystyczny', 'charakterystyczn', 'wielomian'],
                 ['niewystarczaj', 'za malo', 'za mało', 'nie wystarcz'],
                 ['cztery', '4 '],
                 ['suma elementów na przekątnej', 'suma elementow na przekatnej', 'iloczyn', 'dwie informacje'],
             ]),
             solution='Macierz 2×2 ma CZTERY niezależne liczby. Ślad (suma elementów na przekątnej) i wyznacznik to tylko DWIE informacje — więc WYSTARCZAJĄ jedynie do WIELOMIANU CHARAKTERYSTYCZNEGO λ² − (ślad)λ + (wyznacznik), czyli do wartości własnych. Nie opisują pełnej macierzy: można zmienić elementy poza przekątną (zachowując sumę i iloczyn) i dostać inną macierz o tych samych wartościach własnych — a więc także o tym samym śladzie i wyznaczniku. Przykład: [[1, 0], [0, 2]] i [[1, 1], [0, 2]] mają ślad 3 i wyznacznik 2, ale nie są równe. Ślad i wyznacznik NIE WYSTARCZAJĄ do identyfikacji macierzy — potrzeba wszystkich czterech elementów (albo dwóch wartości własnych i dwóch wektorów własnych).',
             expect='Macierz 2×2 ma cztery stopnie swobody; ślad i wyznacznik (dwa parametry) dają tylko wielomian charakterystyczny — nie wystarczają do odróżnienia macierzy.')
]


def fill() -> None:
    register(_T)
