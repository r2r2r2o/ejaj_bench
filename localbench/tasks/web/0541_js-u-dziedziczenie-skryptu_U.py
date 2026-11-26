"""js-u-dziedziczenie-skryptu — JavaScript: skrypt ładowany z zewnątrz przejmuje stronę

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="js-u-dziedziczenie-skryptu", domain="javascript", difficulty=5,
             title="JavaScript: skrypt ładowany z zewnątrz przejmuje stronę",
             prompt=(
                 "Strona ładuje skrypt analityczny z zewnętrznej domeny. Opisz, jak ograniczyć "
                 "szkodę, gdy dostawca zostanie przejęty, i gdzie rozwiązania pozornie "
                 "bezpieczne zawodzą."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["integralnoś", "integralnos", "hash", "skrot", "suma kontroln", "podpis", "sri"],
                 ["sandbox", "izolacj", "ramk", "iframe", "osobny kontekst", "worker"],
                 ["zakres", "uprawnie", "dostęp do danych", "dostep do danych", "ciasteczek", "cookie",
                 "do dom", "dom i ciastecz", "document object model"],
                 ["csp", "polityk", "nagłów", "naglow", "źródł", "zrodl", "allowlist", "lista dozwolon" ],
                 ["własn", "wlasn", "proxy", "serwer", "samodzieln", "zaufan", "dostawc"],
             ]),
             solution=(
                 "Skrypt z obcej domeny działa z pełnymi prawami strony, więc przejęcie dostawcy "
                 "to przejęcie aplikacji. Ograniczenia: (1) INTEGRALNOŚĆ — przypiąć skrót "
                 "(SRI) i wymagać PODPISU, ale to chroni tylko przed zmianą pliku, nie przed "
                 "złośliwą wersją od początku, więc trzeba też PRZEGLĄDAĆ wersje; (2) IZOLACJA — "
                 "uruchomić kod w SANDBOX (osobna ramka bez dostępu do DOM i ciasteczek, "
                 "komunikacja przez komunikaty) albo w WORKERZE; (3) ZASADA NAJMNIEJSZEGO "
                 "DOSTĘPU: nie dawać skryptowi ciasteczek sesyjnych (HttpOnly), nie "
                 "przekazywać danych wrażliwych; (4) CSP z LISTĄ DOZWOLONYCH ŹRÓDEŁ i NONCE "
                 "ogranicza, skąd wolno ładować kod; (5) najlepiej WŁASNE PROXY po stronie "
                 "serwera — przeglądarka gada z twoim serwerem, a nie z dostawcą. Zawodzą: "
                 "sprawdzanie domeny po nazwie (łatwa do podszycia przy błędzie walidacji), "
                 "SRI bez pilnowania aktualizacji (stara wersja z dziurą) oraz CSP w trybie "
                 "tylko raportującym."
             ),
             expect="SRI/podpis, sandbox lub worker, HttpOnly i najmniejszy dostęp, CSP, proxy po stronie serwera.")
]


def fill() -> None:
    register(_T)
