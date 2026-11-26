"""aws-u-multiaccount-strategia — AWS: podział na wiele kont (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="aws-u-multiaccount-strategia", domain="aws", difficulty=5, tags=["statyczna"],
             title="AWS: podział na wiele kont (ultra hard)",
             prompt=(
                 "Firma ma jedno konto AWS i rośnie. Zaprojektuj podział na wiele kont: strukturę, "
                 "sieć, dostęp i rozliczanie."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["organizacj", "organizations", "jednostk", "jednostka organizacyjn", "struktura kont"],
                 ["konto", "kont", "oddzielne konto", "separacj"],
                 ["service control policy", "scp", "polityka organizacji", "guardrail"],
                 ["transit gateway", "tgw", "vpc peering", "shared vpc", "wspólna sieć", "wspolna siec"],
                 ["assume role", "cross-account", "międzykontow", "miedzykontow", "rola"],
                 ["konsolidowane rozliczanie", "consolidated billing", "rabat", "combined usage",
                  "wolumenow"],
             ]),
             solution=(
                 "Struktura: AWS Organizations z jednostkami organizacyjnymi (OU) dzielącymi konta "
                 "po środowisku i funkcji (prod/non-prod, security, log archive, sandbox) — "
                 "osobne KONTO na środowisko, bo to twarda granica izolacji bezpieczeństwa i kwot. "
                 "Guardrails: Service Control Policy (SCP) blokujące np. wyłączanie CloudTrail albo "
                 "tworzenie zasobów poza dozwolonymi regionami. Sieć: Transit Gateway albo shared "
                 "VPC zamiast pajęczyny peeringów. Dostęp: AssumeRole cross-account, nigdy "
                 "klucze w kodzie. Rozliczanie: konsolidowane rozliczanie z Management Account "
                 "daje wspólne rabaty wolumenowe i sumę użycia."
             ),
             expect="Organizations + OU + osobne konta + SCP + TGW + cross-account AssumeRole + consolidated billing.")
]


def fill() -> None:
    register(_T)
