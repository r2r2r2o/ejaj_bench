# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gh-pr-analiza
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""gh-pr-analiza — GitHub: analiza Pull Requesta z CLI

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _gh_pr_case(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        "gh pr list": "gh pr list" in body,
        "label": "--label" in body,
        "state/search": "--state" in body or "--search" in body,
        "gh pr view": "gh pr view" in body,
        "json files": "--json" in body and "files" in body,
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(
        key="gh-pr-analiza", domain="programowanie", level=3, lang="pl", tags=["github"],
        title="GitHub: analiza Pull Requesta z CLI",
        prompt=(
            "Chcesz znaleźć wszystkie PR-y w `django/django` oznaczone etykietą `async` zamknięte w 2025 roku "
            "i wypisać ich tytuły i numery, a następnie sprawdzić, które pliki zmienił PR #12345.\n"
            "Podaj polecenia `gh` (w tym `gh pr list` z filtrami oraz `gh pr view`/`gh pr diff`) w ```bash."
        ),
        max_tokens=700,
        evaluator=lambda text, _r=(""): _gh_pr_case(text),
        expect="gh pr list --repo django/django --label async --state merged --search 'closed:2025' ; gh pr view 12345 --json files",
    )
]


def fill() -> None:
    register(_T)
