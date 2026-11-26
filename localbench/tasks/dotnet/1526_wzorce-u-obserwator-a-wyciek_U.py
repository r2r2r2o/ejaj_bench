"""wzorce-u-obserwator-a-wyciek — Wzorce: obserwatorzy nie są usuwani (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wzorce-u-obserwator-a-wyciek', domain='wzorce',
             difficulty=5,
             tags=[],
             title='Wzorce: obserwatorzy nie są usuwani (U)',
             prompt='Aplikacja działa coraz wolniej po każdej aktualizacji widoku, a obiekty nie znikają z pamięci. Wzorzec obserwatora jest używany poprawnie. Co jest niedopatrzeniem?',
             max_tokens=1100,
             evaluator=must_have([
                 ['lista rośnie', 'lista rosnie', 'referencje do obserwatorów'],
                 ['odsubskrybować', 'odsubskrybowani', 'odpięcie', 'odpiecie'],
                 ['dłużej', 'dluzer', 'żyje dłużej', 'zyje dluzej'],
                 ['cyklu życia', 'cyklu zycia', 'słabych referencji', 'slabych referencji'],
             ]),
             solution='Podmiot trzyma referencje do OBSERWATORÓW i powiadamia ich przy każdej zmianie. Jeśli obserwatorzy nie są USUWANI (odsubskrybowani), lista rośnie, a obiekty pozostają w pamięci, bo podmiot żyje dłużej — to WYCIEK pamięci. Efekt uboczny: każda aktualizacja odwiedza coraz więcej nieaktualnych odbiorców, stąd spadek wydajności. Poprawka: obserwator powinien odsubskrybować się przy końcu swojego CYKLU ŻYCIA (i to jest część kontraktu, nie uprzejmość), a podmiot powinien używać słabych referencji tam, gdzie to możliwe. Zasada: każde zasubskrybowanie musi mieć odpowiadające odpięcie — inaczej długo żyjący podmiot trzyma wszystkich, którzy kiedykolwiek się zapisali.')
]


def fill() -> None:
    register(_T)
