"""ml-u-dryf-a-progi — ML: model traci jakość bez zmiany kodu (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='ml-u-dryf-a-progi', domain='ml',
             difficulty=5,
             tags=['statyczna'],
             title='ML: model traci jakość bez zmiany kodu (U)',
             prompt='Model działał dobrze przez pół roku, a potem dokładność spadła, choć nic nie zmieniono. Jakie zjawisko to tłumaczy i jak je wykrywać?',
             max_tokens=1100,
             evaluator=must_have([
                 ['dryf', 'drift', 'przesunięcie rozkładu', 'przesuniecie rozkladu'],
                 ['danych', 'cech', 'rozkład', 'rozklad'],
                 ['monitor', 'metryk', 'jakoś', 'jakos'],
                 ['okres', 'regularn', 'porówn', 'porown', 'prób', 'prob'],
             ]),
             solution='To DRYF danych (przesunięcie ROZKŁADU): zmienia się populacja, z której przychodzą dane, albo związek między CECHAMI a wynikiem, więc model nauczony na starej populacji traci jakość bez zmiany kodu. Wykrywanie: MONITOROWAĆ metryki jakości na bieżących danych (skuteczność, kalibrację) i rozkłady cech wejściowych, porównując JE z okresem bazowym; alarm, gdy odchylenie przekracza próg. Pomaga podział na okna czasowe i testy statystyczne na różnice rozkładów. Reakcja: douczenie na nowych danych, przegląd cech, a czasem zmiana procesu biznesowego. Zasada: model to produkt, który się starzeje — trzeba go MIERZYĆ regularnie, a nie tylko wdrożyć.')
]


def fill() -> None:
    register(_T)
