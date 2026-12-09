# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-rownanie
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""mat-rownanie — Równanie kwadratowe

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text, scalar
from localbench.tasks import Task, register

_NUMBER = r"[+-]?\d{1,40}(?:[.,]\d{1,40}|\s*/\s*[+-]?\d{1,40})?"


def _quadratic(text: str) -> tuple[float, str]:
    body = presentation_text(text).casefold()
    match = re.fullmatch(
        rf"x[1₁]\s*=\s*({_NUMBER})[ \t]*(?:[,;]|\n)\s*x[2₂]\s*=\s*({_NUMBER})\.?",
        body,
    )
    if not match:
        return 0.0, "oczekiwano wyłącznie dwóch pól x1 i x2, bez sprzecznych dopisków"
    roots = tuple(scalar(value) for value in match.groups())
    if None in roots:
        return 0.0, "niepoprawny zapis liczby"
    first, second = roots
    if first == 2 and second == 3:
        return 1.0, "oba pierwiastki 2 i 3"
    if first == 2 or second == 3:
        return 0.3, "tylko jeden poprawny pierwiastek w odpowiednim polu"
    return 0.0, "brak poprawnych pierwiastków w podanej kolejności"

_T: list[Task] = [
    Task(
        key="mat-rownanie", domain="matematyka", level=2,
        title="Równanie kwadratowe",
        prompt=(
            "Rozwiąż równanie x^2 - 5x + 6 = 0. Podaj oba pierwiastki.\n"
            "Zwróć sam wynik w formacie `x1=<liczba>, x2=<liczba>` (rosnąco)."
        ),
        max_tokens=700,
        evaluator=lambda text, _r=(""): _quadratic(text),
        expect="x1=2, x2=3",
        # Wzorzec był pusty, więc nie dało się powiedzieć, czy sufit oceny jest w
        # ogóle osiągalny — `tests/test_0758` (cel: „nie ma zadań niesprawdzalnych")
        # na tym zadaniu odmawia. Nie jest to treść wymyślona: to dokładnie `expect`
        # i dokładnie to, co wystawia 1,0 własny oceniacz (`first == 2 and second == 3`),
        # zgodnie z poleceniem „rosnąco" (x² − 5x + 6 = 0 ⇒ 2, 3).
        solution="x1=2, x2=3",
    )
]


def fill() -> None:
    register(_T)
