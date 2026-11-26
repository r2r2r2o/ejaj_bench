"""soap-h-namespace-a-wersja — SOAP: przestrzeń nazw a wersja (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='soap-h-namespace-a-wersja', domain='soap', difficulty=3, tags=["edge", "statyczna"],
             title='SOAP: przestrzeń nazw a wersja (H)',
             prompt='Klient wysyła poprawny XML, ale serwer odpowiada błędem „nieznany element”. Co jest najczęstszą przyczyną w SOAP 1.1 i 1.2?',
             max_tokens=900,
             evaluator=must_have([
                 ['namespace', 'przestrzen nazw', 'przestrzeni nazw', 'xmlns'],
                 ['dwa różne elementy', 'dwa rozne elementy', 'schemas.xmlsoap.org', 'w3.org'],
                 ['envelope', 'kopert'],
                 ['wsdl', 'kontrakt'],
             ]),
             solution='W SOAP o znaczeniu elementu decyduje PRZESTRZEŃ NAZW (xmlns), a nie nazwa lokalna: „Envelope” w przestrzeni SOAP 1.1 (http://schemas.xmlsoap.org/soap/envelope/) i w przestrzeni 1.2 (http://www.w3.org/2003/05/soap-envelope) to dla serwera DWA RÓŻNE elementy. Ten sam problem dotyczy nagłówka, ciała i elementów operacji: jeśli klient wygenerował komunikat z innej wersji WSDL niż ta, której słucha serwer, dostaniesz „nieznany element” mimo poprawnie zbudowanego XML. Naprawa: porównaj xmlns z WSDL serwera (element soap:binding, soap12: vs soap:), wygeneruj klienta z AKTUALNEGO WSDL i sprawdź wersję akcji SOAP (SOAPAction w 1.1, parametr action w Content-Type w 1.2 — to kolejna różnica). Diagnostyka: zapisz pełny komunikat i porównaj z przykładem z WSDL, nie z pamięci.',
             expect='Decyduje przestrzeń nazw: SOAP 1.1 i 1.2 mają INNE namespace’y Envelope, więc poprawny XML z niewłaściwym xmlns daje „nieznany element”. Porównaj z WSDL.')
]


def fill() -> None:
    register(_T)
