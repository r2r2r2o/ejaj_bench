# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prog-wzorce
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":800,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""prog-wzorce — Wzorce projektowe

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import matches, Task, register

_T: list[Task] = [
    Task(
        key="prog-wzorce", domain="programowanie", level=2, lang="pl",
        title="Wzorce projektowe",
        prompt=(
            "Dopasuj wzorzec do sytuacji (litera wzorca):\n"
            "1) Potrzebujesz jednej instancji konfiguracji w całej aplikacji.\n"
            "2) Chcesz podmieniać algorytm sortowania w locie.\n"
            "3) Obiekt ma złożoną budowę z wieloma opcjonalnymi polami.\n"
            "A. Builder  B. Strategy  C. Singleton\n"
            "Format: `1-LITERA, 2-LITERA, 3-LITERA`."
        ),
        max_tokens=200,
        evaluator=matches(r"1\s*[-–]\s*c\s*,?\s*2\s*[-–]\s*b\s*,?\s*3\s*[-–]\s*a"),
        expect="1-C, 2-B, 3-A",
    )
]


def fill() -> None:
    register(_T)
