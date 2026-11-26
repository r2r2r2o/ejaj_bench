"""terraform-u-srodowiska-jeden-kod — Terraform: dev/prod z jednego kodu (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="terraform-u-srodowiska-jeden-kod", domain="terraform", difficulty=5, tags=["statyczna"],
             title="Terraform: dev/prod z jednego kodu (ultra hard)",
             prompt=(
                 "Trzeba utrzymać trzy środowiska z tego samego kodu, bez rozjeżdżania się "
                 "konfiguracji. Zaprojektuj strukturę i wskaż ryzyka."
             ),
             max_tokens=700,
             # F0401: workspaces = nazwane stany W JEDNEJ konfiguracji backendu
             # (wspólne poświadczenia); osobny backend/katalog to izolacja uprawnień.
             evaluator=must_have([
                 ["moduł", "modul", "module", "wspólny kod", "wspolny kod"],
                 ["workspace", "katalog", "osobny stan", "oddzielny stan", "per środowisko", "per srodowisko"],
                 ["tfvars", "zmienn", "parametr", "wejści", "wejsci"],
                 ["stan", "state", "backendu", "backend"],
                 ["różnic", "roznic", "jeśli", "jesli", "warunk", "count", "for_each"],
                 ["dryf", "drift", "rozjazd", "plan", "niezmienn", "test"],
                 ["w ramach jednej", "w ramach jednego", "dzielą backend", "dziela backend",
                  "ten sam backend", "wspólne poświadczenia", "wspolne poswiadczenia",
                  "izolacj"],
             ]),
             solution=(
                 "Wspólny MODUŁ z parametrami (zmienne/`tfvars`) i osobne wywołanie na każde "
                 "środowisko — dzięki temu kod jest jeden, a różnice są danymi. Każde środowisko "
                 "musi mieć OSOBNY STAN: workspaces to nazwane stany W RAMACH JEDNEJ konfiguracji "
                 "backendu (wspólne poświadczenia i polityki dostępu), a osobne katalogi z własnym "
                 "backendem dają dodatkowo IZOLACJĘ uprawnień — bo wspólny stan miesza środowiska. "
                 "Różnice między środowiskami wyrażaj ZMIENNYMI, a nie kopiowaniem modułu; unikaj "
                 "rozgałęzień `if` w środku modułu. Ryzyka: DRYF między środowiskami (dev bywa "
                 "„ręcznie poprawiany”), więc `plan` w CI na każdym środowisku i okresowa kontrola "
                 "NIEZMIENNOŚCI."
             ),
             expect="Jeden moduł + tfvars; osobny STAN per środowisko (workspaces w jednym backendzie albo katalogi z izolacją); kontroluj drift.")
]


def fill() -> None:
    register(_T)
