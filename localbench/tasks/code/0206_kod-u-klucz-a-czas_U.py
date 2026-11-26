"""kod-u-klucz-a-czas — Kod: klucz cache liczony z czasu (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='kod-u-klucz-a-czas', domain='kod',
             difficulty=5,
             tags=[],
             title='Kod: klucz cache liczony z czasu (U)',
             prompt='System cache’uje wynik pod kluczem, który zawiera znacznik czasu zaokrąglony do minuty. Raz na jakiś czas dwa żądania dostają różne wyniki dla tych samych danych. Dlaczego?',
             max_tokens=1100,
             evaluator=must_have([
                 ['granic', 'przełom', 'przelom', 'zmian minut', 'zmiana minuty'],
                 ['dwa żądania', 'dwa zadania', 'oba żądania', 'różne klucze', 'rozne klucze'],
                 ['dane', 'parametr', 'argument'],
                 ['tożsamoś', 'tozsamos', 'identyfikator', 'na podstawie danych', 'z danych'],
             ]),
             solution='Po dwóch stronach GRANICY minuty dwa żądania mają RÓŻNE KLUCZE, nawet gdy DANE i PARAMETRY są takie same, więc może dojść do dwóch obliczeń. To nie dowodzi różnych wyników: deterministyczna funkcja przy identycznych wejściach zwróci to samo. Sprawdź ukryte dane zależne od czasu, nieaktualny wpis, wyścig i niedeterminizm. Klucz powinien uwzględniać TOŻSAMOŚĆ wszystkich parametrów wyniku; TTL lub przedział czasowy w kluczu dobiera się do wymagań świeżości i sposobu unieważniania.')
]


def fill() -> None:
    register(_T)
