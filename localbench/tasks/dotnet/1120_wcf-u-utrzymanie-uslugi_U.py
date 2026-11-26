"""wcf-u-utrzymanie-uslugi — WCF: usługa używana przez wiele aplikacji, brak planu rozwoju

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wcf-u-utrzymanie-uslugi", domain="wcf", difficulty=5,
             tags=["statyczna"],
             title="WCF: usługa używana przez wiele aplikacji, brak planu rozwoju",
             prompt=(
                 "Usługa obsługuje aplikacje desktopowe, mobilne i integrację partnerską. Każda "
                 "grupa ma inne potrzeby, a każda zmiana kończy się awarią u kogoś. Opisz plan "
                 "uporządkowania i wskaż, co jest trudne."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["umow", "kontrakt", "interfejs", "opis", "wsdl"],
                 ["wersj", "now", "osobn", "równolegl", "rownolegl", "rozdziel"],
                 ["zgodnośc", "zgodnosc", "wstecz", "niekompatybiln", "okres przejściow", "okres przejsciow"],
                 ["telemetr", "metryk", "użycie", "uzycie", "któr", "ktory", "monitor", "zużycie", "zuzycie"],
                 ["wspóln", "wspoln", "warstw", "adapter", "pośredn", "posredn", "logik"],
             ]),
             solution=(
                 "Plan: (1) ustalić, że UMOWA to produkt — z WERSJONOWANIEM i jawną polityką "
                 "ZGODNOŚCI WSTECZ; (2) rozdzielić potrzeby: wspólną LOGIKĘ trzymać w jednej "
                 "WARSTWIE, a dla różnych grup wystawić osobne UMOWY (wersje) zamiast jednego "
                 "konglomeratu z opcjonalnymi polami; (3) zmiany niekompatybilne wdrażać jako "
                 "NOWĄ wersję RÓWNOLEGLE, z OKRESEM PRZEJŚCIOWYM i datą wyłączenia starej; (4) "
                 "mieć TELEMETRIĘ UŻYCIA — które operacje i wersje woła który klient; bez tego "
                 "wyłączenie jest zgadywaniem; (5) POŚREDNIA WARSTWA (ADAPTER) po stronie "
                 "odbiorców, żeby zmiany kontraktu nie rozchodziły się po całym kodzie. Trudne: "
                 "koordynacja zespołów o różnych cyklach wydawniczych; utrzymywanie kilku wersji "
                 "naraz (koszt i ryzyko rozjazdu logiki); klienci, których nie da się zmienić "
                 "(stare aplikacje desktopowe); brak telemetrii, który blokuje wygaszanie; oraz "
                 "„drobne” wyjątki w kontrakcie, które z czasem tworzą nieprzewidywalne API."
             ),
             expect="Kontrakt jako produkt z wersjami, wspólna logika i osobne umowy, telemetria użycia, warstwa pośrednia; trudna koordynacja.")
]


def fill() -> None:
    register(_T)
