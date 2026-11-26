"""tf-state — Terraform: stan zdalny i blokada

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="tf-state", domain="terraform", difficulty=3, lang="pl",
        title="Terraform: stan zdalny i blokada",
        prompt=(
            "Wyjaśnij w maksymalnie 5 zdaniach: (1) dlaczego stan Terraform powinien być w backendzie zdalnym, "
            "(2) jak działa blokada stanu (state locking) i co się dzieje bez niej, (3) jak zabezpieczyć plik stanu "
            "przed wyciekiem sekretów."
        ),
        max_tokens=500,
        evaluator=any_group([["zdaln", "remote", "s3", "backend"], ["blokad", "lock", "dynamodb"], ["sekret", "szyfrow", "wrazliw", "encrypt", "plaintext"]]),
        expect="Współdzielony stan w zdalnym backendzie, blokada serializuje zapisy, szyfrowanie i ograniczony dostęp.",
    )
]


def fill() -> None:
    register(_T)
