"""winforms-u-timer-reentrancy — WinForms: timer szybszy niż obsługa

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-u-timer-reentrancy", domain="winforms", tags=["statyczna"], difficulty=5,
             title="WinForms: timer szybszy niż obsługa",
             prompt=(
                 "Zdarzenie System.Windows.Forms.Timer odpala się co dwieście milisekund, a synchroniczna obsługa trwa czasem pół "
                 "sekundy. Opisz skutki i rozwiązania."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["wątek", "watek", "message", "ui"],
                 ["stop", "start", "wyłącz", "wylacz", "flaga"],
                 ["tło", "tlo", "async", "await"],
                 ["opóźnien", "opoznien", "dryf", "lag", "pomijan", "gubion"],
             ]),
             solution=("System.Windows.Forms.Timer działa na wątku UI. Długi synchroniczny Tick "
                       "blokuje komunikaty i opóźnia następne wywołania; pomijane interwały nie "
                       "tworzą kolejki osobnego zdarzenia dla każdego okresu. To samo w sobie nie "
                       "jest reentrancy; może się ona pojawić przy DoEvents lub async Tick po await. "
                       "Przenieś długą pracę w tło i wróć z wynikiem na UI; użyj Stop/Start w finally "
                       "albo flagi, żeby nie rozpoczynać kolejnej pracy. Interwał nie gwarantuje "
                       "dokładnego harmonogramu."),
             expect="Forms.Timer: blokada UI i pomijane/opóźnione takty, reentrancy tylko przy oddaniu sterowania; ogranicz nakładanie i przenieś pracę w tło.")
]


def fill() -> None:
    register(_T)
