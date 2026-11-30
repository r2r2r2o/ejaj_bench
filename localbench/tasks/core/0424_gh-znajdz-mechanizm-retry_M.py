# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gh-znajdz-mechanizm-retry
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
"""gh-znajdz-mechanizm-retry — GitHub: znajdź mechanizm ponowień (retry)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _gh_retry_case(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        "gh search/api": ("gh search" in body) or ("gh api" in body),
        "repo requests": "psf/requests" in body or "--repo" in body,
        "urllib3/Retry": "urllib3" in body or "retry" in body,
        "max_retries": "max_retries" in body or "max retries" in body,
        "HTTPAdapter": "httpadapter" in body,
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(
        key="gh-znajdz-mechanizm-retry", domain="programowanie", level=3, lang="pl", tags=["github"],
        title="GitHub: znajdź mechanizm ponowień (retry)",
        prompt=(
            "W publicznym repozytorium `psf/requests` znajdź, gdzie i jak realizowany jest mechanizm ponowień "
            "(retry) żądań HTTP.\n"
            "Podaj: (1) polecenia `gh` do znalezienia tego miejsca, (2) nazwę modułu/klasy, (3) który parametr "
            "z `HTTPAdapter`/`Session` trzeba ustawić, aby włączyć retry, (4) maksymalną liczbę prób w typowym "
            "przykładzie z dokumentacji.\nFormat: komendy w ```bash, odpowiedź w 2-3 zdaniach."
        ),
        max_tokens=800,
        evaluator=lambda text, _r=(""): _gh_retry_case(text),
        expect="gh search code 'Retry' --repo psf/requests; urllib3 Retry, max_retries w HTTPAdapter",
    )
]


def fill() -> None:
    register(_T)
