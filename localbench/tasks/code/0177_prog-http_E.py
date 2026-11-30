# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prog-http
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
"""prog-http — HTTP: kody i semantyka

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="prog-http", domain="programowanie", level=2, lang="pl",
        title="HTTP: kody i semantyka",
        prompt=(
            "Do czego służą kody HTTP: 301, 401, 403, 429? Podaj po jednym zdaniu + przykładzie użycia.\n"
            "Format: cztery linie `KOD: wyjaśnienie`."
        ),
        max_tokens=600,
        evaluator=any_group([["301"], ["401"], ["403"], ["429"]]),
        expect="301: trwałe przekierowanie, 401: brak uwierzytelnienia, 403: brak uprawnień, 429: rate limit.",
    )
]


def fill() -> None:
    register(_T)
