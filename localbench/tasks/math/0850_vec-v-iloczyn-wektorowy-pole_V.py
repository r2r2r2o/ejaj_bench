"""vec-v-iloczyn-wektorowy-pole — Wektory: iloczyn wektorowy a pole (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.vector_review import vector_review

_T: list[Task] = [
    Task(key='vec-v-iloczyn-wektorowy-pole', domain='wektory',
             difficulty=4,
             tags=[],
             title='Wektory: iloczyn wektorowy a pole (V)',
             prompt='Trójkąt rozpięty na dwóch wektorach ma wierzchołki w punkcie zaczepienia i na końcach wektorów. Jak policzyć jego pole i dlaczego połowa, a nie całość?',
             max_tokens=950,
             evaluator=vector_review(must_have([
                 ['iloczyn wektorowy', 'iloczynu wektorowego', 'cross'],
                 ['prostopadł', 'prostopadl', 'prostopadły do obu'],
                 ['przekątn', 'przekatn', 'dwa razy'],
                 ['równoległobok', 'rownoleglobok', 'wyznacznik'],
             ]), 'triangle'),
             solution='Pole trójkąta to POŁOWA długości ILOCZYN WEKTOROWY dwu boków wychodzących z jednego wierzchołka: P = ½·|a × b|. Skąd połowa: iloczyn wektorowy daje wektor PROSTOPADŁY do obu, a jego długość równa się polu RÓWNOLEGŁOBOKU rozpiętego na tych wektorach — a trójkąt z przekątną to dokładnie połowa tego równoległoboku. W dwu wymiarach wystarczy wartość bezwzględna wyznacznika: ½·|x1·y2 - x2·y1|. Uwaga na kolejność: a × b i b × a mają przeciwne zwroty, więc znak mówi o orientacji, a pole bierze się z wartości bezwzględnej.',
             expect='Pole trójkąta to POŁOWA długości ILOCZYN WEKTOROWY dwu boków wychodzących z jednego wierzchołka: P = ½·|a × b|.')
]


def fill() -> None:
    register(_T)
