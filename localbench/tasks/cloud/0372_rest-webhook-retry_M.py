# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rest-webhook-retry
# verifier_kind=consistency
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""rest-webhook-retry — REST: webhooki i retry

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="rest-webhook-retry", domain="rest", level=3, lang="pl",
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
