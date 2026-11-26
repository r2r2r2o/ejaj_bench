"""stat-u-test-wielokrotny — Statystyka: wiele testów bez korekty (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='stat-u-test-wielokrotny', domain='statystyka',
             difficulty=5,
             tags=[],
             title='Statystyka: wiele testów bez korekty (U)',
             prompt='Zespół porównuje dwadzieścia wariantów i znajduje jeden „istotny” wynik. Czy to dowód? Jak policzyć ryzyko i co zrobić?',
             max_tokens=1100,
             evaluator=must_have([
                 ['wielokrotn', 'wielokrotnego', 'wielu testów', 'wielu testow'],
                 ['fałszyw', 'falszyw', 'przypadk', 'losow'],
                 ['korekt', 'bonferroni', 'holm', 'fdr', 'benjamini'],
                 ['poziom istotnoś', 'poziomu istotnosci', 'alfa', 'α', '0,05'],
             ]),
             solution='Przy DWUDZIESTU niezależnych testach na poziomie istotności 0,05 oczekujemy jednego FAŁSZYWEGO trafienia nawet wtedy, gdy żaden wariant naprawdę nie działa — prawdopodobieństwo co najmniej jednego wynosi około 64%. Sam „istotny” wynik bez KOREKTY na WIELOKROTNOŚĆ nie jest więc dowodem. Poprawki: korekta Bonferroniego (podzielić POZIOM ISTOTNOŚCI przez liczbę testów), metoda Holma (mocniejsza, krokowa) albo kontrola odsetka fałszywych odkryć (FDR, Benjamini-Hochberg) przy wielu porównaniach eksploracyjnych. Dodatkowo: potwierdzić wynik na nowych danych i podać przedział ufności, a nie tylko wartość p.')
]


def fill() -> None:
    register(_T)
