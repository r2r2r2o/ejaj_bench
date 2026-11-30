# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-sudoku
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""log-sudoku — Logika: uzupełnij Sudoku

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _sudoku(text: str) -> tuple[float, str]:
    from localbench.util import numbers

    found = numbers(text or "")
    for v in found:
        if abs(v - 24) < 1e-9:
            return 1.0, "poprawnie 24 (45 − 21)"
    return 0.0, f"oczekiwano 24, znaleziono {found[:5]}"

_T: list[Task] = [
    Task(key="log-sudoku", domain="logika", level=3, lang="pl",
         title="Logika: uzupełnij Sudoku",
         prompt=("Wiersz Sudoku ma już wpisane 1, 2, 3, 4, 5 i 6 (w dowolnych kolumnach). Ile wynosi suma "
                 "trzech brakujących cyfr w tym wierszu? Format: `Suma: <liczba>`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _sudoku(t),
         expect="Suma: 24 — brakuje 7, 8, 9 (45 − 21 = 24).")
]


def fill() -> None:
    register(_T)
