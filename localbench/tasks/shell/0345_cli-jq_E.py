"""cli-jq — CLI: jq do ekstrakcji danych

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _jq(text: str) -> tuple[float, str]:
    body = text or ""
    checks = {
        "jq": "jq" in body,
        "select size": "select" in body and "size" in body,
        "sort_by": "sort_by" in body or "sort" in body,
        "reverse/descending": "reverse" in body or "descending" in body or "-r" in body,
        "format name: size": "name" in body and ":" in body,
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(
        key="cli-jq", domain="bash", difficulty=2, lang="pl",
        title="CLI: jq do ekstrakcji danych",
        prompt=(
            "Masz plik `data.json` z listą obiektów `{\"name\": \"x\", \"size\": 12}`. Napisz polecenie z `jq`, "
            "które wypisze nazwy obiektów o `size > 10`, posortowane po `size` malejąco, w formacie `name: size`."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _jq(text),
        expect='jq -r \'[.[] | select(.size > 10)] | sort_by(.size) | reverse[] | "\\(.name): \\(.size)"\' data.json',
    )
]


def fill() -> None:
    register(_T)
