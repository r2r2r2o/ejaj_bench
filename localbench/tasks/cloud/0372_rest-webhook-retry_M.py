"""rest-webhook-retry — REST: webhooki i retry

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="rest-webhook-retry", domain="rest", difficulty=3, lang="pl",
        title="REST: webhooki i retry",
        prompt=(
            "Dostawca webhooków ma zagwarantować dostarczenie zdarzenia mimo awarii odbiorcy. Opisz: "
            "(1) mechanizm ponowień (backoff), (2) jak uniknąć podwójnego przetworzenia, (3) jak zweryfikować "
            "autentyczność żądania. Po jednym konkretnym rozwiązaniu."
        ),
        max_tokens=800,
        evaluator=any_group([["exponential", "backoff", "wykładnicz"], ["idempotenc", "idempotency", "dedup", "klucz"], ["hmac", "podpis", "signature", "sekret"]]),
        expect="exponential backoff + idempotency key + HMAC",
    )
]


def fill() -> None:
    register(_T)
