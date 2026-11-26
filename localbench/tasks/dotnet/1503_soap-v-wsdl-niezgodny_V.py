"""soap-v-wsdl-niezgodny — SOAP: klient wygenerowany z innej wersji WSDL (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='soap-v-wsdl-niezgodny', domain='soap',
             difficulty=4,
             tags=['statyczna'],
             title='SOAP: klient wygenerowany z innej wersji WSDL (V)',
             prompt='Usługa działa, a klient wysyła żądanie, które serwer odrzuca jako niepoprawne. WSDL jest dostępny. Co najczęściej się nie zgadza i jak sprawdzić?',
             max_tokens=950,
             evaluator=must_have([
                 ['wsdl'],
                 ['namespace', 'przestrzeń nazw', 'przestrzen nazw'],
                 ['generuj', 'wygenerowan', 'regeneracj', 'odśwież', 'odswiez'],
                 ['wersj', 'schemat', 'xsd', 'kontrakt'],
             ]),
             solution='Najczęściej nie zgadza się KONTRAKT: klient został WYGENEROWANY z innej WERSJI WSDL albo innego SCHEMATU (XSD), więc elementy mają inne NAMESPACE, inną kolejność albo inne typy. SOAP jest czuły na przestrzeń nazw — ta sama nazwa w innym NAMESPACE to inny element, a serwer odrzuca żądanie jako niepoprawne, bez wyjaśnienia. Diagnostyka: porównać WSDL, z którego wygenerowano klienta, z tym publikowanym obecnie; sprawdzić komunikaty walidacji po stronie serwera. Naprawa: REGENERACJA klienta z aktualnego WSDL (albo uzgodnienie wersji kontraktu) i ponowne wdrożenie. Zasada: przy SOAP traktować WSDL jak wersjonowany KONTRAKT, a nie dokumentację — każda zmiana wymaga regeneracji klientów.',
             expect='Najczęściej nie zgadza się KONTRAKT: klient został WYGENEROWANY z innej WERSJI WSDL albo innego SCHEMATU (XSD), więc elementy mają inne NAMESPACE, inną kolejność albo inne typy.')
]


def fill() -> None:
    register(_T)
