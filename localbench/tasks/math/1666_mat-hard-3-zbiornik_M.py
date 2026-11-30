# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-hard-3-zbiornik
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""mat-hard-3-zbiornik — Matematyka: napełnianie i opróżnianie

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="mat-hard-3-zbiornik", domain="matematyka", level=3,
             title="Matematyka: napełnianie i opróżnianie",
             prompt=("Pierwszy kran napełnia zbiornik w 5 h, drugi w 15 h, odpływ opróżnia go "
                     "w 10 h. Wszystkie trzy otwarte jednocześnie — po ilu godzinach zbiornik "
                     "się napełni? Pamiętaj, że strumienie się sumują (odpływ działa przeciwnie). "
                     "Podaj liczbę godzin."),
             max_tokens=700,
             evaluator=number_is(6.0, tol=0.02),
             expect="6 godzin. Wydajność netto: 1/5 + 1/15 − 1/10 = 6/30 + 2/30 − 3/30 = 5/30 "
                    "= 1/6 zbiornika na godzinę, więc pełny zbiornik to 6 h. Wynik 6 NIE "
                    "występuje w treści — trzeba go policzyć. Pułapka: pominięcie odpływu daje "
                    "3,75 h (1/5 + 1/15 = 4/15).",
             solution="Wydajności: kran 1 = 1/5, kran 2 = 1/15, odpływ = −1/10 (na godzinę). "
                      "Suma: 6/30 + 2/30 − 3/30 = 5/30 = 1/6 zbiornika na godzinę. "
                      "Pełny zbiornik: 6 godzin.")
]


def fill() -> None:
    register(_T)
