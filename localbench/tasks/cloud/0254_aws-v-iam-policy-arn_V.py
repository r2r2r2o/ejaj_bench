# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-v-iam-policy-arn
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
"""aws-v-iam-policy-arn — AWS: dlaczego polityka nie działa (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="aws-v-iam-policy-arn", domain="aws", level=5, tags=["statyczna"],
             title="AWS: dlaczego polityka nie działa (very hard)",
             prompt=(
                 "Polityka IAM wygląda poprawnie i przyznaje `s3:GetObject`, ale rola wciąż dostaje "
                 "AccessDenied. Podaj możliwe przyczyny i jak je rozstrzygnąć."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["bucket policy", "polityka bucketu", "polityka kubełka", "kubelka", "resource policy",
                  "polityka zasobu"],
                 ["deny", "odmow", "wyraźna odmowa", "wyrazna odmowa", "explicit deny"],
                 ["arn", "zły arn", "zly arn", "bucket/", "kubełk", "kubelk", "gwiazdk"],
                 ["zaufania", "trust", "assume role", "przejęcie roli", "przejecie roli", "trust policy"],
                 ["cloudtrail", "symulator", "simulate", "access analyzer", "log"],
             ]),
             solution=(
                 "Najczęstsze przyczyny: DENY w polityce zasobu (bucket policy) — jawna odmowa "
                 "wygrywa z każdym Allow; zły ARN w `Resource` (brak `/*`, zła nazwa kubełka, inny "
                 "account); polityka zaufania roli (trust policy) nie pozwala na AssumeRole; albo "
                 "jest SCP/organization policy blokująca akcję. Rozstrzygnięcie: IAM Policy "
                 "Simulator, CloudTrail z powodem odmowy i Access Analyzer."
             ),
             expect="Jawny Deny w bucket policy, zły ARN, trust policy lub SCP; diagnoza w CloudTrail.")
]


def fill() -> None:
    register(_T)
