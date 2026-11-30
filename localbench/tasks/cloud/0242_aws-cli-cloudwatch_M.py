# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-cli-cloudwatch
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""aws-cli-cloudwatch — AWS CLI: CloudWatch Logs Insights

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _cli_cw(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        "start-query": "start-query" in body or "filter-log-events" in body,
        "log-group": "--log-group-name" in body,
        "query-string": "--query-string" in body or "query-string" in body,
        "filtr ERROR": "error" in body,
        "group by": "stats" in body and ("by endpoint" in body or "by " in body),
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(
        key="aws-cli-cloudwatch", domain="aws", level=3, lang="pl",
        title="AWS CLI: CloudWatch Logs Insights",
        prompt=(
            "Napisz polecenie AWS CLI uruchamiające zapytanie CloudWatch Logs Insights na grupie "
            "`/aws/lambda/api` za ostatnie 15 minut: policz zdarzenia z błędem (`level=ERROR`) i pogrupuj po "
            "funkcji `endpoint`. Polecenie ma zwracać wynik (`--query`/`--output`)."
        ),
        max_tokens=400,
        evaluator=lambda text, _r=(""): _cli_cw(text),
        expect="aws logs start-query --log-group-name /aws/lambda/api --start-time ... --end-time ... --query-string 'fields @timestamp | filter level=\"ERROR\" | stats count(*) by endpoint'",
    )
]


def fill() -> None:
    register(_T)
