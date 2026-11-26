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
        key="aws-cli-cloudwatch", domain="aws", difficulty=3, lang="pl",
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
