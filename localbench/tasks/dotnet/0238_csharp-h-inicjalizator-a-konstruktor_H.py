"""csharp-h-inicjalizator-a-konstruktor — C#: inicjalizator właściwości a konstruktor (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='csharp-h-inicjalizator-a-konstruktor', domain='csharp', difficulty=3, tags=["edge"],
             title='C#: inicjalizator właściwości a konstruktor (H)',
             prompt='Klasa ma właściwość public int X { get; } = 5; a konstruktor bezparametrowy przypisuje X = 10. Co zwróci new K().X i w jakiej kolejności wykonywane są te przypisania?',
             max_tokens=900,
             evaluator=must_have([
                 ['zwróci 10', 'zwroci 10', 'wynik to 10', 'odpowie 10'],
                 ['najpierw', 'przed konstruktor', 'pierwsze'],
                 ['potem', 'nadpis', 'nadpisuje', 'przesłania'],
                 ['tylko w konstruktorze', 'tylko przez', 'nie można zmienić', 'nie mozna zmienic'],
             ]),
             solution='Zwróci 10. Kolejność wykonania: NAJPIERW działają inicjalizatory pól i właściwości (w kolejności deklaracji w klasie), POTEM ciało konstruktora — więc przypisanie w konstruktorze NADPISUJE wartość z inicjalizatora. Warto wiedzieć, że inicjalizator wykonuje się PRZED wywołaniem konstruktora bazowego, a pola readonly można ustawiać TYLKO W KONSTRUKTORZE (albo w inicjalizatorze), więc właściwość tylko do odczytu z wartością 5 i przypisaniem w konstruktorze jest legalna. Pułapka: w klasach z wieloma konstruktorami łańcuch „: this(...)” powoduje, że inicjalizatory wykonują się RAZ, a nie raz na każdy konstruktor.',
             expect='10 — inicjalizatory działają najpierw, potem ciało konstruktora nadpisuje wartość.')
]


def fill() -> None:
    register(_T)
