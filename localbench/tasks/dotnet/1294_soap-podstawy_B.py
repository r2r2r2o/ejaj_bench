"""soap-podstawy — SOAP: koperta i różnice wobec REST (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="soap-podstawy", domain="soap", kind="text", difficulty=1,
             tags=["statyczna"],
             title="SOAP: koperta i różnice wobec REST (banalne)",
             prompt=("Z czego składa się komunikat SOAP i czym różni się od REST? "
                     "Wymień elementy koperty i powiedz, jaki protokół transportowy jest typowy."),
             max_tokens=450,
             evaluator=must_have([
                 [["envelope", "koperta"]],
                 [["header", "naglow"]],
                 [["body", "cial"]],
                 [["xml"]],
                 [["http", "https", "smtp"]],
             ]),
             expect="Koperta SOAP = Envelope (Header opcjonalny + Body, ewentualnie Fault). "
                    "Wiadomość jest w XML, zwykle transportowana po HTTP/HTTPS, z WSDL opisującym "
                    "kontrakt. REST to styl oparty na zasobach i metodach HTTP, a SOAP to protokół "
                    "z własną kopertą i kontraktem.",
             solution="SOAP to protokół: Envelope, opcjonalny Header, Body (i Fault w razie błędu), "
                      "wszystko w XML, zwykle po HTTP/HTTPS (bywa SMTP). Kontrakt opisuje WSDL. "
                      "REST to styl architektoniczny na zasobach i metodach HTTP, bez koperty.")
]


def fill() -> None:
    register(_T)
