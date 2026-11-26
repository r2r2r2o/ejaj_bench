"""ef-u-async-w-petli — EF: `await` w pętli zamiast jednego zapytania (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='ef-u-async-w-petli', domain='entityframework',
             difficulty=5,
             tags=['statyczna'],
             title='EF: `await` w pętli zamiast jednego zapytania (U)',
             prompt='Pętla pobiera po kolei pojedyncze encje i wykonuje sto zapytań asynchronicznie. Strona działa, ale wolno. Co zmienić, żeby nie zmieniać logiki?',
             max_tokens=1100,
             # F0411: sto lookupów to sto zapytań (niekoniecznie 1+N) — grupa kosztu
             # przyjmuje też round trips i zachowanie semantyki wyniku bez żargonu.
             evaluator=must_have([
                 ['jedno zapytanie', 'jednym zapytaniem', 'contains', 'where in', 'zbiorcz'],
                 ['n+1', 'suma czekań', 'suma czekan', 'żądanie sieciowe', 'sto zapytań',
                  '100 zapytań', 'round trip', 'round-trip', 'roundtrip', 'kolejność',
                  'kolejnosc', 'powtórzen', 'powtorzen', 'brakujące klucze',
                  'brakujace klucze', 'semantyk'],
                 ['kluczy', 'klucze', 'warunek po zbiorze', 'contains'],
                 ['jednym zapytaniem', 'spada do jednego'],
             ]),
             solution='Pętla z await wykonuje sto osobnych zapytań (jak N+1, tylko asynchronicznie) — każde żądanie sieciowe trwa, a suma czekań rośnie. Zmiana bez ruszania logiki: zebrać KLUCZE z LISTY i pobrać wszystkie encje JEDNYM zapytaniem (warunek po zbiorze, np. Contains albo WHERE IN), a potem dopasować w pamięci. Liczba zapytań spada do jednego, a wynik jest ten sam. Jeśli potrzebne są też zależności, dołączyć je do tego samego zapytania. Uwaga na rozmiar: przy bardzo wielu kluczach dzielić na partie. Zasada: await w pętli nie jest błędem samym w sobie, ale sto zapytań zamiast jednego jest błędem projektowym.')
]


def fill() -> None:
    register(_T)
