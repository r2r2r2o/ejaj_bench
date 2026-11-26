"""vb-u-watki-a-forma — VB.NET: aktualizacja formularza z wątku w tle (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='vb-u-watki-a-forma', domain='vbnet',
             difficulty=5,
             tags=['statyczna'],
             title='VB.NET: aktualizacja formularza z wątku w tle (U)',
             prompt='Wątek w tle aktualizuje kontrolkę i pojawia się błąd o nieprawidłowym wątku. Jak to zrobić poprawnie i dlaczego samo sprawdzenie nie wystarcza?',
             max_tokens=1100,
             evaluator=must_have([
                 ['invoke', 'marshaling'],
                 ['wątku interfejsu', 'watku interfejsu', 'tylko z wątku'],
                 ['wyścig', 'wyscig', 'uchwyt kontrolki', 'między sprawdzeniem'],
                 ['w środku', 'w srodku', 'bezpieczniej'],
             ]),
             solution='Kontrolki można modyfikować tylko z WĄTKU INTERFEJSU, więc aktualizacja z wątku w tle musi być przekazana przez INVOKE (albo BeginInvoke) z DELEGATEM. Sprawdzenie InvokeRequired jest poprawne, ale samo nie wystarcza: między SPRAWDZENIEM a wywołaniem uchwyt kontrolki może zniknąć (kontrolka została usunięta), co daje WYŚCIG. Bezpieczniej: wywołać Invoke i w środku sprawdzić stan, albo użyć asynchronicznego wzorca z await i aktualizacją po powrocie do wątku interfejsu. Zasada: marshaling do wątku interfejsu wykonuje się jednym wywołaniem, a warunek sprawdza się w środku, nie na zewnątrz.')
]


def fill() -> None:
    register(_T)
