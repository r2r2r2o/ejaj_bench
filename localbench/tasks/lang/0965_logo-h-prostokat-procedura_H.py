# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logo-h-prostokat-procedura
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""logo-h-prostokat-procedura — Logo: procedura z dwoma parametrami

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="logo-h-prostokat-procedura", domain="logo", level=4, tags=["edge", "statyczna"],
             title="Logo: procedura z dwoma parametrami",
             prompt=(
                 "Zdefiniuj procedurę `prostokat :a :b`, która rysuje prostokąt o bokach :a i :b "
                 "i kończy w punkcie startu. Zwróć kod w ```logo."
             ),
             max_tokens=450,
             evaluator=must_have([
                 ["to prostokat :a :b", "to prostokat :a :b"],
                 ["repeat 2", "2 ["],
                 ["fd :a", "forward :a"],
                 ["rt 90", "right 90"],
                 ["fd :b", "forward :b"],
             ]),
             solution=(
                 "to prostokat :a :b\n"
                 "  repeat 2 [fd :a rt 90 fd :b rt 90]\n"
                 "end\n\n"
                 "prostokat 120 60"
             ),
             expect="""repeat 2 [fd :a rt 90 fd :b rt 90].

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: to prostokat :a :b, to prostokat :a :b.""")
]


def fill() -> None:
    register(_T)
