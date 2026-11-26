"""bash-u-while-read-podpowloka — Bash: pętla czyta dane, a licznik zostaje zero (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='bash-u-while-read-podpowloka', domain='bash',
             difficulty=5,
             tags=[],
             title='Bash: pętla czyta dane, a licznik zostaje zero (U)',
             prompt='Skrypt czyta plik w pętli i zwiększa licznik, po pętli licznik wynosi zero, choć wiersze zostały przetworzone. Co jest przyczyną i jakie są dwa sposoby naprawy?',
             max_tokens=1100,
             evaluator=must_have([
                 ['podpowłok', 'podpowlok', 'subshell', 'rura', 'potok', '|'],
                 ['osobny proces', 'kopi', 'dziedzicz', 'nie wida'],
                 ['process substitution', 'przekierowan', 'redirekt'],
                 ['<', 'nie w potoku', 'bez rury', 'petla bez potoku', 'pętla bez potoku'],
             ]),
             solution='Gdy pętla jest po prawej stronie POTOKU (rury), bash uruchamia ją w PODPOWŁOCE — osobnym procesie, który dostaje KOPIĘ zmiennych, a zmiany nie wracają do procesu nadrzędnego. Stąd licznik w środku rośnie, a po zakończeniu widać zero. Dwa sposoby naprawy: (1) uniknąć potoku — przekierować plik na wejście pętli (`while read ...; do ...; done < plik`), wtedy pętla działa w bieżącej powłoce; (2) użyć PROCESS SUBSTITUTION (`done < <(polecenie)`), które również zostawia pętlę w bieżącej powłoce, a wynik polecenia podaje przez przekierowanie. Trzecia możliwość: policzyć wiersze po zakończeniu potoku, ale to zmienia logikę. Warto też pamiętać o `lastpipe` w bashu — opcja zmienia zachowanie, ale jest nieprzenośna.')
]


def fill() -> None:
    register(_T)
