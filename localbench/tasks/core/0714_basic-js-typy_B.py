"""basic-js-typy — JS: typy (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _typeof(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {"number": "number" in body, "string": "string" in body, "boolean": "boolean" in body,
              "undefined": "undefined" in body, "object": "object" in body}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="basic-js-typy", domain="javascript", difficulty=1, lang="pl", title="JS: typy (banalne)",
         prompt="Podaj typ `typeof` dla: `42`, `'abc'`, `true`, `undefined`, `null`. Format: `42: X, 'abc': Y, ...`.",
         max_tokens=200, evaluator=lambda t, _=(""): _typeof(t),
         expect="42: number, 'abc': string, true: boolean, undefined: undefined, null: object (historyczny błąd JS).")
]


def fill() -> None:
    register(_T)
