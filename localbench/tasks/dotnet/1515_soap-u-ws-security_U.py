"""soap-u-ws-security — SOAP: uwierzytelnianie w nagłówku a bezpieczeństwo (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='soap-u-ws-security', domain='soap',
             difficulty=5,
             tags=['statyczna'],
             title='SOAP: uwierzytelnianie w nagłówku a bezpieczeństwo (U)',
             prompt='Usługa SOAP wymaga uwierzytelnienia, a zespół dopisuje nazwę użytkownika i hasło do treści żądania. Co jest nie tak i jakie są poprawne warianty?',
             max_tokens=1100,
             evaluator=must_have([
                 ['ws-security', 'wss', 'wsse', 'nagłówk'],
                 ['hasło', 'haslo', 'plain', 'jawn'],
                 ['podpis', 'szyfrowan', 'podpisan', 'certyfikat'],
                 ['https', 'tls', 'transport'],
             ]),
             solution='Dopisanie DANYCH do treści żądania jest niepoprawne: uwierzytelnienie należy do NAGŁÓWKA bezpieczeństwa (WS-SECURITY albo nagłówki HTTP), a nie do ładunku, bo tylko wtedy da się je poddać obróbce przez warstwę protokołu. Hasło przesyłane JAWNIE w komunikacie jest niebezpieczne — potrzebny jest HTTPS/TLS w warstwie TRANSPORTU, a przy wyższych wymaganiach PODPIS i SZYFROWANIE części komunikatu (WS-Security z certyfikatami). Poprawne warianty: uwierzytelnienie w nagłówku z hasłem (tylko po TLS), token (SAML albo binarny), podpisany element z kluczem. Zasada: nie wymyślać własnego schematu — korzystać z WS-Security i TLS, a dane logowania trzymać w nagłówku, nie w treści.')
]


def fill() -> None:
    register(_T)
