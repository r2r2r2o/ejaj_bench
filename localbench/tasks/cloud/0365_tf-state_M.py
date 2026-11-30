# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tf-state
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""tf-state — Terraform: stan zdalny i blokada

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="tf-state", domain="terraform", level=3, lang="pl",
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
