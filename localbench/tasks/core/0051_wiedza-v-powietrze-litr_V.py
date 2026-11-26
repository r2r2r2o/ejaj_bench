"""wiedza-v-powietrze-litr — Wiedza: ile waży litr powietrza (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wiedza-v-powietrze-litr', domain='wiedza',
             difficulty=4,
             tags=[],
             title='Wiedza: ile waży litr powietrza (V)',
             prompt='Ile w przybliżeniu waży litr powietrza w warunkach pokojowych? Podaj wynik i uzasadnij rząd wielkości.',
             max_tokens=950,
             evaluator=must_have([
                 ['1,2', '1.2', '1,3', '1.3'],
                 ['gęstość', 'gestosc', 'kg/m3', 'kg/m³', 'kilogram na metr'],
                 ['litr to', 'decymetr sześcienny', 'dm3', 'dm³', 'tysiąc'],
                 ['wod', '1000 razy', 'tysiąc razy', 'razy cięższ'],
             ]),
             solution='Litr powietrza waży około 1,2 grama. Powietrze ma GĘSTOŚĆ około 1,2 kg/m³ w warunkach pokojowych, a litr to decymetr sześcienny, czyli tysięczna część metra sześciennego: 1,2 kg / 1000 = 1,2 g. Dla porównania litr wody waży kilogram, więc powietrze jest około 1000 razy lżejsze od wody — stąd błąd intuicji, że litr powietrza „coś waży”.',
             expect='Litr powietrza waży około 1,2 grama.')
]


def fill() -> None:
    register(_T)
