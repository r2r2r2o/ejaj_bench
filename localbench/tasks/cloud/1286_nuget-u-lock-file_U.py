"""nuget-u-lock-file — NuGet: przywracanie bierze inne wersje na serwerze (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='nuget-u-lock-file', domain='nuget',
             difficulty=5,
             tags=['statyczna'],
             title='NuGet: przywracanie bierze inne wersje na serwerze (U)',
             prompt='Lokalnie budowanie daje inne wersje pakietów niż na serwerze budowania, choć plik projektu się nie zmienił. Co sprawia, że przywracanie nie jest odtwarzalne?',
             max_tokens=1100,
             evaluator=must_have([
                 ['lock', 'pliku blokady', 'packages.lock.json'],
                 ['restore', 'przywrac'],
                 ['tranzytywn', 'pośredni', 'posredni', 'zależnoś', 'zaleznos'],
                 ['zmienn', 'zakres', 'widełk', 'widelk', 'gwiazdk'],
             ]),
             solution='Przywracanie może wybrać różne WERSJE zależności TRANZYTYWNYCH, bo zakresy wersji dopuszczają wieloznaczność, a w międzyczasie mogły pojawić się nowsze pakiety. Rozwiązanie: włączyć plik BLOKADY (packages.lock.json) i przywracać w trybie LOCKED — wtedy RESTORE musi użyć dokładnie zapisanych wersji i kończy się błędem, jeśli się nie da. Dodatkowo: unikać ZAKRESÓW i gwiazdek w wersjach zależności bezpośrednich, a podnosić wersje świadomie. Dzięki temu budowanie na serwerze jest odtwarzalne. Zasada: to, co nie jest zapisane w repozytorium, nie jest odtwarzalne — plik blokady jest częścią kodu.')
]


def fill() -> None:
    register(_T)
