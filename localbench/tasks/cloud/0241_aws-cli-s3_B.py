# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-cli-s3
# verifier_kind=consistency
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""aws-cli-s3 — AWS CLI: kopiowanie z filtrem

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _cli_s3(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        "aws s3api/s3": "aws s3" in body,
        "bucket acme-logs": "acme-logs" in body,
        "--query": "--query" in body,
        "--output": "--output" in body,
        "filtr daty": "lastmodified" in body or "older" in body or "date" in body,
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(
        key="aws-cli-s3", domain="aws", level=1, lang="pl",
        title="AWS CLI: kopiowanie z filtrem",
        prompt=(
            "Napisz jedno polecenie AWS CLI, które wylistuje obiekty z `s3://acme-logs/2026/` starsze niż 30 dni "
            "i zapisze ich nazwy do pliku `stare.txt`. Użyj `--query` i `--output text`."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _cli_s3(text),
        expect="aws s3api list-objects-v2 --bucket acme-logs --prefix 2026/ --query \"Contents[?LastModified<=`<date>`].Key\" --output text > stare.txt",
    )
]


def fill() -> None:
    register(_T)
