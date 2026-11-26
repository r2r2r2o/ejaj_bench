"""rest-v-429-retry-after — REST: klient ignoruje nagłówek ponowień (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='rest-v-429-retry-after', domain='rest',
             difficulty=4,
             tags=[],
             title='REST: klient ignoruje nagłówek ponowień (V)',
             prompt='Usługa zwraca kod 429 z informacją, po jakim czasie można ponowić, ale klient ponawia natychmiast i ruch rośnie. Jak zaprojektować poprawne ponawianie?',
             max_tokens=950,
             evaluator=must_have([
                 ['too many requests', 'limit zapytań', 'limit zapytan', 'przeciążonej'],
                 ['retry-after', 'retry after'],
                 ['wykładnicz', 'wykladnicz', 'backoff', 'losow', 'jitter', 'opóźnien', 'opoznien'],
                 ['honorow', 'respekt', 'uwzględni', 'uwzgledni', 'posłuch', 'posluch', 'zastosuj'],
             ]),
             solution='Kod 429 (Too Many Requests) i nagłówek RETRY-AFTER mówią wprost, kiedy wolno ponowić. Klient, który ponawia NATYCHMIAST, dokłada ruch do już przeciążonej usługi — klasyczna pętla pogorszenia. Poprawnie: HONOROWAĆ RETRY-AFTER (odczekać podany czas, a nie własny), a gdy nagłówka nie ma — użyć WYKŁADNICZEGO opóźnienia z LOSOWYM rozrzutem (backoff + jitter), żeby wszyscy klienci nie uderzyli jednocześnie. Trzeba też ograniczyć liczbę prób i po wyczerpaniu zgłosić błąd, a nie próbować w nieskończoność. Ponawianie ma sens tylko dla błędów przejściowych — 429, 503, timeouts; przy 400 czy 401 ponowienie nic nie zmieni.',
             expect='Kod 429 (Too Many Requests) i nagłówek RETRY-AFTER mówią wprost, kiedy wolno ponowić.')
]


def fill() -> None:
    register(_T)
