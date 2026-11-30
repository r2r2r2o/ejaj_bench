# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-iam-role-vs-user
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""aws-iam-role-vs-user — IAM: rola czy użytkownik

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _iam_role(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    role = "rol" in body
    rotation = any(k in body for k in ("rotacj", "rotację", "tymczasow", "sts", "instance profile"))
    return (0.6 * role + 0.4 * rotation), f"rola={role}, rotacja/STS={rotation}"

_T: list[Task] = [
    Task(
        key="aws-iam-role-vs-user", domain="aws", level=2, lang="pl",
        title="IAM: rola czy użytkownik",
        prompt=(
            "Aplikacja uruchomiona na EC2 potrzebuje dostępu do DynamoDB. Czy należy utworzyć użytkownika IAM "
            "z kluczami dostępowymi, czy rolę? Odpowiedz `Rola`/`Użytkownik` i uzasadnij w jednym zdaniu, "
            "odnosząc się do rotacji poświadczeń."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _iam_role(text),
        expect="Rola IAM (instance profile) — automatyczna rotacja poświadczeń",
    )
]


def fill() -> None:
    register(_T)
