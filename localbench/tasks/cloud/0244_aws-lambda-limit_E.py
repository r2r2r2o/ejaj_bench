# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-lambda-limit
# verifier_kind=consistency
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""aws-lambda-limit — Lambda: limit czasu (timeout)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="aws-lambda-limit", domain="aws", level=2, lang="pl",
        title="Lambda: limit czasu (timeout)",
        prompt=(
            "Funkcja API Gateway -> Lambda ma domyślny timeout 3 s, przetwarza zapytanie w 12 s. "
            "Podaj dwa poprawne rozwiązania architektoniczne (nie 'podnieś timeout') i wskaż to, "
            "które jest właściwe dla synchronicznego API."
        ),
        max_tokens=400,
        evaluator=any_group([["kolejk", "sqs", "eventbridge"], ["asynchroniczn", "webhook", "polling", "paginacj"], ["ses", "nie dotyczy", "nie nadaje", "synchronicz"]]),
        expect="asynchronicznie przez SQS + polling/webhook; synchroniczne API nie powinno trwać 12 s",
    )
]


def fill() -> None:
    register(_T)
