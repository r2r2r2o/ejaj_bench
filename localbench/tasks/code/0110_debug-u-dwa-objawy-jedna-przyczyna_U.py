"""debug-u-dwa-objawy-jedna-przyczyna — Debug: dwa różne objawy, jedna przyczyna (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='debug-u-dwa-objawy-jedna-przyczyna', domain='debug',
             difficulty=5,
             tags=[],
             title='Debug: dwa różne objawy, jedna przyczyna (U)',
             prompt='Po wdrożeniu raporty pokazują zaniżone sumy, a równocześnie czas odpowiedzi wzrósł trzykrotnie. Nikt nie zmieniał logiki sumowania. Jaka jedna zmiana może tłumaczyć oba objawy?',
             max_tokens=1100,
             evaluator=must_have([
                 ['filtr', 'uprawnie', 'join', 'złączen', 'zlaczen', 'wiersz', 'dane'],
                 ['mniej', 'odrzuc', 'pomija', 'uby', 'wyklucz'],
                 ['koszt', 'woln', 'wydłuż', 'wydluz', 'spowal'],
                 ['porówn', 'porown', 'diagnost', 'profil', 'plan', 'sprawd'],
             ]),
             solution=("Na przykład dodany FILTR uprawnień ODRZUCA część WIERSZY przed "
                       "sumowaniem, a jego KOSZTOWNA funkcja wydłuża czas. To hipoteza: "
                       "porównaj dane wejściowe i filtry przed i po wdrożeniu oraz profil "
                       "i plan wykonania. Sam brak zwykłego indeksu może spowolnić zapytanie, "
                       "ale nie powinien zmieniać poprawnego wyniku agregacji."))
]


def fill() -> None:
    register(_T)
