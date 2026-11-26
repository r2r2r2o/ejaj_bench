"""debug-v-cache-przy-obciazeniu — Debug: błąd widoczny tylko pod obciążeniem (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='debug-v-cache-przy-obciazeniu', domain='debug',
             difficulty=4,
             tags=[],
             title='Debug: błąd widoczny tylko pod obciążeniem (V)',
             prompt='Funkcja zwraca poprawne wyniki przy jednym użytkowniku, a przy stu zwraca czasem dane innego użytkownika. Testy jednostkowe przechodzą. Co jest najbardziej prawdopodobną przyczyną i jak ją potwierdzić?',
             max_tokens=950,
             evaluator=must_have([
                 ['współdziel', 'wspoldziel', 'global', 'statyczn', 'wspóln', 'wspoln'],
                 ['wątk', 'watk', 'równoleg', 'rownoleg', 'kontekst'],
                 ['klucz', 'parametr', 'zależn', 'zalezn', 'argument'],
                 ['obciążeni', 'obciazeni', 'równoległ', 'rownolegl', 'test obciążeniowy'],
             ]),
             solution='Najbardziej prawdopodobna przyczyna to WSPÓŁDZIELONY stan: bufor, CACHE albo pole STATYCZNE trzymane poza żądaniem. Przy jednym użytkowniku nadpisanie jest niewidoczne, przy wielu WĄTKI piszą do tego samego miejsca i jeden odczytuje dane drugiego. Testy jednostkowe przechodzą, bo wywołują funkcję szeregowo i w jednym kontekście. Potwierdzenie: uruchomić funkcję RÓWNOLEGLE z różnymi parametrami (np. identyfikatorem użytkownika) i sprawdzić, czy wynik zależy od KLUCZA, czy od tego, kto wywołał ostatni — wtedy widać przeciek. Naprawa: stan trzymany per żądanie, a klucz cache musi zawierać wszystkie parametry, od których zależy wynik.',
             expect='Klucz cache bez parametru żądania (np. bez identyfikatora użytkownika).')
]


def fill() -> None:
    register(_T)
