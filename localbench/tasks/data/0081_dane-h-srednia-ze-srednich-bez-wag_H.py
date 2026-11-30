# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=dane-h-srednia-ze-srednich-bez-wag
# verifier_kind=rubric_judge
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""dane-h-srednia-ze-srednich-bez-wag — Dane: średnia z dwóch działów liczona bez wag (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="dane-h-srednia-ze-srednich-bez-wag", domain="dane",
             level=4, tags=["edge"],
             title="Dane: średnia z dwóch działów liczona bez wag (H)",
             prompt=(
                 "Dział A ma 10 osób i średnią pensję 4000 zł. Dział B ma 30 osób i średnią "
                 "8000 zł. Prezes policzył średnią firmową jako (4000 + 8000) / 2 = 6000 zł. "
                 "O ile złotych się pomylił i jaka jest prawdziwa średnia?"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["7000", "7 000"],
                 ["10 i 30", "10 oraz 30", "40 osób", "40 osob", "40 pracownik"],
                 ["wag", "ważon", "wazon", "liczebnoś", "liczebnos"],
                 ["zaniż", "zaniz", "niedoszac", "za mał", "za mal", "poniżej", "ponizej"],
                 ["1000", "1 000"],
             ]),
             solution=(
                 "Razem jest 40 osób. Średnia ważona to (10 × 4000 + 30 × 8000) / 40 = 7000 zł. "
                 "Prezes zaniżył wynik o 1000 zł: więcej osób pracuje w dziale "
                 "z wyższą średnią pensją."
             ),
             expect="""7000 zł; wynik 6000 zł jest zaniżony o 1000 zł.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: 10 i 30, 10 oraz 30, 40 osób, 40 osob, 40 pracownik, wag, ważon, wazon, liczebnoś, liczebnos.""")
]


def fill() -> None:
    register(_T)
