# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fil-b-prawo-wylaczonego
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""fil-b-prawo-wylaczonego — Logika: prawo wyłączonego środka

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fil-b-prawo-wylaczonego", domain="filozofia", level=1,
             title="Logika: prawo wyłączonego środka",
             prompt=(
                 "Jak nazywa się prawo głoszące, że każde zdanie jest albo prawdziwe, "
                 "albo fałszywe — trzeciej możliwości nie ma? Podaj nazwę."
             ),
             max_tokens=200,
             evaluator=must_have([["wyłączonego środka", "wyłączony środek",
                                   "tertium non datur", "wylaczonego srodka", "dwuwartościowości", "dwuwartosciowosci", "biwalencj"]]),
             solution="Prawo wyłączonego środka (łac. tertium non datur).",
             expect="Prawo wyłączonego środka (łac. tertium non datur).")
]


def fill() -> None:
    register(_T)
