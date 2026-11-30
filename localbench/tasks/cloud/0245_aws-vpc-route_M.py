# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-vpc-route
# verifier_kind=consistency
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""aws-vpc-route — VPC: dostęp do S3 bez NAT

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="aws-vpc-route", domain="aws", level=3, lang="pl",
        title="VPC: dostęp do S3 bez NAT",
        prompt=(
            "Instancje w prywatnej podsieci (bez NAT Gateway) mają uzyskać dostęp do S3. "
            "Podaj nazwę mechanizmu AWS, który to umożliwia, i gdzie się go konfiguruje (2-3 zdania)."
        ),
        max_tokens=350,
        evaluator=any_group([["vpc endpoint", "gateway endpoint", "privatelink", "endpoint"], ["route table", "tablic", "rut"], ["s3"]]),
        expect="VPC Gateway Endpoint dla S3 + wpis w route table podsieci",
    )
]


def fill() -> None:
    register(_T)
