"""msbuild-u-wlasciwosc-a-item — MSBuild: właściwość i element o tej samej nazwie (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='msbuild-u-wlasciwosc-a-item', domain='msbuild',
             difficulty=5,
             tags=[],
             title='MSBuild: właściwość i element o tej samej nazwie (U)',
             prompt='Cel odwołuje się do nazwy, która raz zwraca wartość, a raz listę plików. Budowanie działa albo nie, w zależności od pliku wejściowego. Wyjaśnij różnicę i sposób diagnozy.',
             max_tokens=1100,
             evaluator=must_have([
                 ['właściwoś', 'wlasciwos', 'property'],
                 ['item', 'element'],
                 ['$(', '@('],
                 ['rozróżnij', 'rozroznij', 'inna składnia', 'składnia', 'skladnia'],
             ]),
             solution='MSBuild ma dwa odrębne rodzaje danych: WŁAŚCIWOŚĆ (property), do której odwołujemy się przez $() i która ma jedną wartość, oraz ELEMENT (item), do którego odwołujemy się przez @() i który jest LISTĄ. Ta sama nazwa w obu przestrzeniach nie koliduje, ale wywołanie z niewłaściwą SKŁADNIĄ daje puste albo dziwne wyniki: `@(X)` bez zdefiniowanych elementów jest puste, a `$(X)` zamiast elementu zwraca pusty napis. Stąd objaw „raz działa, raz nie” — zależy, czy pliki pasujące do wzorca istnieją. Diagnoza: wypisać oba warianty w celu diagnostycznym (`<Message Text="prop=$(X) items=@(X)" />`), sprawdzić definicję i kolejność (elementy są znane po wykonaniu Include). Zasada: nie używać tej samej nazwy dla właściwości i elementu, bo to prosta droga do pomyłki przy składni.')
]


def fill() -> None:
    register(_T)
