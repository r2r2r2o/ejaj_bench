# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-zbiornik
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""rozum-zbiornik — Problem z kranami

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(
        key="rozum-zbiornik", domain="rozumowanie", level=3,
        title="Problem z kranami",
        prompt=(
            "Do pustego zbiornika woda wpływa dwoma kranami: pierwszy napełniłby go w 6 godzin, "
            "drugi w 12 godzin. Trzeci otwór to ODPŁYW, który opróżnia PEŁNY zbiornik w 9 godzin. "
            "Wszystkie trzy są otwarte jednocześnie od pustego zbiornika.\n"
            "Po ilu godzinach zbiornik się napełni? Podaj wynik."
        ),
        max_tokens=700,
        # WADA #68 (znaleziona przez ocenę zewnętrzną): było `number_is(4.8, tol=0.05)`,
        # a poprawna odpowiedź to 8 godzin:
        #     1/6 + 1/12 - 1/8 = 4/24 + 2/24 - 3/24 = 3/24 = 1/8 zbiornika na godzinę
        #     => 8 godzin do pełna.
        # `expect` też kłamał („= 5/24”), więc kontrola spójności referencji
        # (validate_tasks) tego NIE łapała: referencja była równie błędna jak klucz.
        # 4.8 to wynik odwrotnego zadania (odpływ 1/8 zamiast… — bez znaczenia:
        # liczba jest po prostu zła). Poprawna odpowiedź dostawała 0.0.
        # Dane dobrane tak, żeby ODPOWIEDŹ nie występowała w treści zadania:
        # 1/6 + 1/12 - 1/9 = 6/36 + 3/36 - 4/36 = 5/36 zbiornika na godzinę,
        # czyli 36/5 = 7,2 godziny. Wcześniejsza wersja (odpływ 8 h) dawała
        # wynik 8, a prompt zawierał „w 8 godzin” — więc SAM PROMPT dostawał
        # punkt (złapały to testy `no_task_scored_by_its_own_prompt`).
        evaluator=number_is(7.2, tol=0.05),
        expect="7,2 h (1/6 + 1/12 - 1/9 = 5/36 zbiornika na godzinę, czyli 36/5)",
    )
]


def fill() -> None:
    register(_T)
