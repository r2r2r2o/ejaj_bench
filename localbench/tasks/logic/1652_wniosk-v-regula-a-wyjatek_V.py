"""wniosk-v-regula-a-wyjatek — Wnioskowanie: reguła i wyjątek w jednym zbiorze (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wniosk-v-regula-a-wyjatek', domain='wnioskowanie',
             difficulty=4,
             tags=[],
             title='Wnioskowanie: reguła i wyjątek w jednym zbiorze (V)',
             prompt='Zbiór faktów zawiera regułę „jeśli A to B” oraz fakt „A i nie B”. System nie zgłasza błędu, a odpowiedzi są dziwne. Co to znaczy logicznie i jak to wykryć?',
             max_tokens=950,
             evaluator=must_have([
                 ['niespójny', 'niespojny', 'sprzeczny'],
                 ['nie a albo b', 'równoważna', 'rownowazna'],
                 ['z fałszu wynika', 'z falszu wynika', 'wynika wszystko'],
                 ['walidacja konsystencji', 'konsystencji', 'przed wnioskowaniem'],
             ]),
             solution='Reguła „jeśli A to B” jest równoważna zdaniu „nie A albo B”. Zbiór z faktem „A i nie B” wymusza, że A jest prawdziwe i B fałszywe — wtedy reguła jest FAŁSZYWA. Zbiór jest więc NIESPÓJNY (SPRZECZNY) i zgodnie z logiką wynika z niego wszystko, dlatego system „nie zgłasza błędu”, a odpowiedzi są dowolne: z fałszu wynika każde zdanie. To nie błąd wnioskowania, a wadliwa baza wiedzy. Wykrywanie: walidacja KONSYSTENCJI przed wnioskowaniem — sprawdzić, czy żaden fakt nie przeczy REGULE, i zgłosić konflikt zamiast odpowiadać. W systemach produkcyjnych dodaje się priorytety i obsługę wyjątków, ale wyjątek musi być jawny, a nie ukryty w danych.',
             expect='Reguła „jeśli A to B” jest równoważna zdaniu „nie A albo B”.')
]


def fill() -> None:
    register(_T)
