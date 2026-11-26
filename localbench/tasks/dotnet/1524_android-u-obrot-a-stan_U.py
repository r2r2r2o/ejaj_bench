"""android-u-obrot-a-stan — Android: obrót ekranu gubi dane formularza (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='android-u-obrot-a-stan', domain='android',
             difficulty=5,
             tags=['statyczna'],
             title='Android: obrót ekranu gubi dane formularza (U)',
             prompt='Po obrocie ekranu formularz jest pusty albo stan wraca do początkowego. Jak zachować stan i czym to się różni od zapisu trwałego?',
             max_tokens=1100,
             evaluator=must_have([
                 ['zapisz stan', 'savedinstancestate', 'onsaveinstancestate'],
                 ['obrót', 'obrot', 'konfiguracj', 'odtworz'],
                 ['viewmodel', 'przetrwa'],
                 ['trwał', 'trwal', 'baz', 'plik', 'proces'],
             ]),
             solution='Obrót ekranu niszczy aktywność i tworzy nową, więc stan w polach ginie. Rozwiązania: (1) zachować stan w mechanizmie systemowym (ZAPISZ STAN instancji) — dobry dla małych danych, które trzeba odtworzyć po ODTWORZENIU; (2) trzymać stan w VIEWMODEL, który PRZETRWA zmianę konfiguracji; (3) dla danych, które mają zostać po zamknięciu aplikacji, użyć zapisu TRWAŁEGO (baza, plik, preferencje). To trzy różne poziomy: zmiana konfiguracji, cykl życia procesu i trwałość danych. Zasada: nie trzymać istotnego stanu wyłącznie w aktywności, a wybierać mechanizm zależnie od tego, jak długo stan ma żyć.')
]


def fill() -> None:
    register(_T)
