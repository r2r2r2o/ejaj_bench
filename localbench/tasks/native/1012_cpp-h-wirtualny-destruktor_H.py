"""cpp-h-wirtualny-destruktor — C++: brak wirtualnego destruktora (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='cpp-h-wirtualny-destruktor', domain='cpp', difficulty=3, tags=["edge"],
             title='C++: brak wirtualnego destruktora (H)',
             prompt='Klasa bazowa ma metodę wirtualną, ale destruktor nie-wirtualny. Obiekt klasy pochodnej usuwany przez wskaźnik bazy — co się dzieje?',
             max_tokens=900,
             evaluator=must_have([
                 ['wyciek', 'nie wywoła', 'nie wywola', 'nie zostanie'],
                 ['destruktor bazowy', 'destruktor klasy pochodnej', '~b()',
                  # F0531: krótszy wariant
                  'destruktor pochodnej'],
                 ['wirtualnego destruktora', 'musi być wirtualny', 'musi byc wirtualny'],
                 ['undefined', 'niezdefiniowan', 'zachowanie'],
             ]),
             solution='Usunięcie obiektu pochodnego przez wskaźnik na bazę bez WIRTUALNEGO destruktora to ZACHOWANIE NIEZDEFINIOWANE: standard nie daje przyrzeczenia, że „woła się tylko destruktor bazowy” — to tylko obraz typowy (undefined, wyciek MOŻE wyglądać tak, że destruktor klasy pochodnej NIE ZOSTANIE wywołany, więc zasoby zwalniane w nim — uchwyty plików, bufory, blokady — przeciekają). Żadnego wyniku nie wolno zakładać. Reguła: jeśli klasa ma choć jedną funkcję WIRTUALNĄ, destruktor też musi być wirtualny (w C++11 „virtual ~B() = default;”). Alternatywy: final na klasie pochodnej albo chroniony destruktor nie-wirtualny w bazie, jeśli obiektów nie wolno usuwać przez wskaźnik bazy. Warto też pamiętać o odwrotnej pułapce: destruktor wirtualny wywołuje kod z klasy pochodnej w czasie niszczenia bazy, więc nie wolno w nim wołać metod wirtualnych zależnych od stanu pochodnej — te są już częściowo zniszczone.',
             expect='Zachowanie niezdefiniowane: woła się tylko destruktor bazowy, więc destruktor pochodnej nie zwalnia zasobów (wyciek). Reguła: klasa z metodą wirtualną wymaga wirtualnego destruktora.')
]


def fill() -> None:
    register(_T)
