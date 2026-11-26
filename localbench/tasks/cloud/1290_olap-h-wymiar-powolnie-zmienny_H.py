"""olap-h-wymiar-powolnie-zmienny — OLAP: wymiar powoli zmienny typ 2 (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='olap-h-wymiar-powolnie-zmienny', domain='olap', difficulty=3, tags=["edge", "statyczna"],
             title='OLAP: wymiar powoli zmienny typ 2 (H)',
             prompt='Raport pokazuje, że klient z 2023 roku miał przypisany region, którego wtedy jeszcze nie było. Jaki mechanizm wymiaru za to odpowiada?',
             max_tokens=900,
             evaluator=must_have([
                 ['typ 2', 'scd', 'historyz', 'wersj'],
                 ['nadpis', 'nadpisuje', 'aktualizuj', 'jeden wiersz'],
                 ['valid from', 'valid to', 'okresem obowiązywania', 'okresem obowiazywania'],
                 ['klucz', 'surrogat'],
             ]),
             solution='Raport czyta BIEŻĄCY wiersz wymiaru, a ten został NADPISANY przy zmianie atrybutu (to wymiar typu 1). Wymiar POWOLI ZMIENNY typu 2 (SCD2) rozwiązuje to przez HISTORYZACJĘ: każda zmiana dodaje NOWY wiersz z okresem OBOWIĄZYWANIA (valid from / valid to, ewentualnie flaga „czy bieżący”), a fakty wskazują na wersję przez KLUCZ ZASTĘPCZY (surrogate key), nie przez identyfikator biznesowy. Wtedy sprzedaż z 2023 łączy się z wersją wymiaru, która wtedy obowiązywała. Warunek poprawności: przy łączeniu trzeba użyć zakresu czasowego, a nie samego klucza klienta; wiersz musi mieć dokładnie jeden okres bez luki i bez nakładania. Wymiar typu 2 rośnie, więc planuje się go jak każdą tabelę historyczną — to koszt, ale jedyny sposób, by raporty historyczne były odtwarzalne.',
             expect='Wymiar został nadpisany (typ 1). Historyzacja SCD2: nowy wiersz na każdą zmianę, okres obowiązywania i klucz zastępczy w faktach.')
]


def fill() -> None:
    register(_T)
