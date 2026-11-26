"""wniosk-u-kolejnosc-regul — Wnioskowanie: kolejność reguł zmienia wynik (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key='wniosk-u-kolejnosc-regul', domain='wnioskowanie',
             difficulty=5,
             tags=[],
             title='Wnioskowanie: kolejność reguł zmienia wynik (U)',
             prompt='System ma dwie reguły prowadzące do przeciwnych wniosków i w zależności od uruchomienia wynik jest inny. Jak działa silnik wnioskowania i jak uzyskać przewidywalność?',
             max_tokens=1100,
             evaluator=reject_specific_claim(must_have([
                 ['priorytet', 'kolejnoś', 'kolejnos', 'konflikt'],
                 ['agenda', 'aktywacj', 'semantyk', 'strategi'],
                 ['determinizm', 'deterministyczn', 'przewidywaln', 'remis'],
                 ['testy regresyjne', 'testów regresyjnych', 'testow regresyjnych', 'wersj'],
             ]), [r'gdy dwie prowadza do sprzecznych wnioskow, wygrywa pierwsza dopasowana']),
             solution=('Nie wiadomo, jaki silnik i strategia rozstrzyga konflikt. Dopasowane reguły '
                       'mogą trafić do agendy; zależnie od semantyki może wykonać się jedna albo '
                       'kilka, a późniejszy zapis może nadpisać poprzedni. Pierwsza dopasowana '
                       'nie wygrywa uniwersalnie. Aby uzyskać determinizm, określ politykę '
                       'konfliktu, jawne priorytety i sposób rozstrzygania remisów oraz efekty '
                       'działań reguł. Ustal wersje reguł i fakty wejściowe; stosuj testy regresyjne.'),
        )
]


def fill() -> None:
    register(_T)
