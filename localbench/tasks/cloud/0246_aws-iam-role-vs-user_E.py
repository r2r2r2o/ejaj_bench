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
        key="aws-iam-role-vs-user", domain="aws", difficulty=2, lang="pl",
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
