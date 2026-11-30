# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prog-big-o
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":1000,"typ":"string","wynik_pole":"wynik"}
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
"""prog-big-o — Złożoność obliczeniowa

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _eval_big_o(text: str) -> tuple[float, str]:
    body = (text or "").lower().replace(" ", "")
    checks = [
        any(k in body for k in ("log", "logarytm")),
        any(k in body for k in ("o(n)", "on)", "o (n)")),
        any(k in body for k in ("o(1)", "o1)")),
    ]
    return sum(checks) / 3, f"1={checks[0]}, 2={checks[1]}, 3={checks[2]}"

_T: list[Task] = [
    Task(
        key="prog-big-o", domain="programowanie", level=2, lang="pl",
        title="Złożoność obliczeniowa",
        prompt=(
            "Podaj złożoność czasową (notacja O) dla: (1) wyszukiwanie binarne w posortowanej tablicy, "
            "(2) dodanie elementu na początek listy w Pythonie (`list.insert(0, x)`), "
            "(3) sprawdzenie obecności klucza w słowniku (dict).\n"
            "Format: `1) ..., 2) ..., 3) ...`."
        ),
        max_tokens=250,
        evaluator=lambda text, _r=(""): _eval_big_o(text),
        expect="O(log n) / O(n) / O(1)",
    )
]


def fill() -> None:
    register(_T)
