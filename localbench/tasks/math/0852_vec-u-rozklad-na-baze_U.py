"""vec-u-rozklad-na-baze — Wektory: rozkład na bazę nieortogonalną (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='vec-u-rozklad-na-baze', domain='wektory',
             difficulty=5,
             tags=[],
             title='Wektory: rozkład na bazę nieortogonalną (U)',
             prompt='Wektor jest rozkładany na dwa wektory bazowe, które nie są prostopadłe. Wzory z rzutem dają zły wynik. Dlaczego i jak policzyć współczynniki poprawnie?',
             max_tokens=1100,
             evaluator=must_have([
                 ['nie są prostopadłe', 'nie sa prostopadle', 'nie prostopadł', 'nie prostopadl'],
                 ['układ równań', 'uklad rownan', 'cramera'],
                 ['wyznacznik', 'odwrotn', 'odwrotnej', 'eliminacj', 'gauss', 'rozwiąż układ', 'rozwiaz układ', 'rozwiaz uklad'],
                 ['alfa', 'α', 'β', 'beta', 'cramera'],
             ]),
             solution='Wzór z rzutem (współczynnik = iloczyn skalarny / długość²) działa TYLKO dla bazy ORTOGONALNEJ, bo opiera się na tym, że rzut na jeden wektor nie ma składowej w drugim. Przy wektorach, które NIE SĄ PROSTOPADŁE, składowe się mieszają i wynik jest błędny. Poprawnie: rozwiązać UKŁAD RÓWNAŃ v = α·b1 + β·b2, czyli macierz z kolumnami b1, b2 i wektorem v; rozwiązanie daje WYSPÓŁCZYNNIKI α i β. Dla dwóch wymiarów wystarczy WYZNACZNIK (wzory Cramera): α = det(v, b2)/det(b1, b2), β = det(b1, v)/det(b1, b2). Większa wymiarowość wymaga odwrócenia macierzy albo rozwiązania układu. Jeśli baza ma być ortogonalna, można ją najpierw zortogonalizować (Gram-Schmidt) — wtedy proste wzory wracają.')
]


def fill() -> None:
    register(_T)
