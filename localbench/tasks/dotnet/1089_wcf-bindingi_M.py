"""wcf-bindingi — WCF: wybór bindingu

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="wcf-bindingi", domain="wcf", difficulty=3, tags=STATIC,
             title="WCF: wybór bindingu",
             prompt=("Czym różnią się `basicHttpBinding`, `wsHttpBinding` i `netTcpBinding`? "
                     "Kiedy wybrać który?"),
             max_tokens=1000,
             evaluator=must_have([["basichttpbinding"], ["wshttpbinding"], ["nettcpbinding"],
                                  ["http", "tcp"]]),
             expect="`basicHttpBinding` — zgodność z ASMX/WS-I Basic Profile, SOAP 1.1, brak "
                    "zaawansowanego bezpieczeństwa. `wsHttpBinding` — WS-*, niezawodność i "
                    "bezpieczeństwo, SOAP 1.2. `netTcpBinding` — binarny po TCP, najszybszy, "
                    "tylko w sieci wewnętrznej.")
]


def fill() -> None:
    register(_T)
