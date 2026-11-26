"""alg-u-pamiec-a-czas — Algorytmy: kompromis pamięć–czas (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='alg-u-pamiec-a-czas', domain='algorytmy',
             difficulty=5,
             tags=[],
             title='Algorytmy: kompromis pamięć–czas (U)',
             prompt='Jedno rozwiązanie liczy wynik w czasie kwadratowym bez dodatkowej pamięci, drugie w czasie liniowym, ale zużywa dużo pamięci. Jak wybrać i kiedy kompromis się odwraca?',
             max_tokens=1100,
             evaluator=must_have([
                 ['bez dodatkowej pamięci', 'bez dodatkowej pamieci', 'małym zbiorze', 'malym zbiorze'],
                 ['trade-off', 'zamian', 'wymian'],
                 ['limit', 'ogranicz', 'brakuje', 'wyczerp'],
                 ['punkt przecięcia', 'punkt przeciecia', 'skal'],
             ]),
             solution='Wybór zależy od tego, który zasób jest ograniczeniem: przy małym zbiorze różnica czasu jest nieistotna, a prostsze rozwiązanie bez dodatkowej PAMIĘCI jest bezpieczniejsze. Przy dużych danych liniowe rozwiązanie wygrywa, dopóki PAMIĘĆ się mieści — a gdy przekroczy LIMIT, algorytm zaczyna używać wymiany na dysk i staje się wolniejszy niż wersja kwadratowa. Praktyka: liczyć nie złożoność, a konkretny ROZMIAR danych i dostępną pamięć; rozważyć rozwiązanie pośrednie (przetwarzanie w kawałkach, struktura kompaktowa) i mierzyć. Kompromis odwraca się przy wzroście n: pamięć rośnie liniowo, a czas kwadratowy — kwadratowo, więc punkt przecięcia istnieje i warto go policzyć, a nie zgadywać.')
]


def fill() -> None:
    register(_T)
