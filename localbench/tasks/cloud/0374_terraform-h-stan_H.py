"""terraform-h-stan — Terraform: rola pliku stanu (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="terraform-h-stan", domain="terraform", difficulty=3, tags=["edge", "statyczna"],
             title="Terraform: rola pliku stanu (hard)",
             prompt=(
                 "Dwa zespoły pracują na tym samym kodzie Terraform, każdy trzyma stan "
                 "lokalnie. Zespół A utworzył instancję, zespół B jej nie widzi i tworzy "
                 "drugą. Wyjaśnij rolę stanu i podaj rozwiązanie."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["stan", "state", "terraform.tfstate"],
                 ["mapowanie", "odwzorow", "wiąże", "wiaze", "przypisuje", "zasób do"],
                 ["zdaln", "remote", "backend", "s3", "lock"],
                 ["blokad", "lock", "konflikt", "wyścig", "wyscig"],
             ]),
             solution=(
                 'Stan (`terraform.tfstate`) to MAPOWANIE zasobów z kodu na rzeczywiste '
                 'obiekty w chmurze + ich atrybuty. Bez wspólnego stanu każdy zespół ma '
                 'własne mapowanie, więc B nie wie o instancji A i tworzy duplikat. '
                 'Rozwiązanie: zdalny backend (S3 + DynamoDB do blokad albo Terraform Cloud) '
                 '— wspólny stan i blokada, która zapobiega równoczesnym zmianom.'
             ),
             expect="Stan = mapowanie kod→rzeczywistość; zdalny backend z blokadą.")
]


def fill() -> None:
    register(_T)
