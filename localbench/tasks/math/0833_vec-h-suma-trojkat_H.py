# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-h-suma-trojkat
# verifier_kind=rubric_judge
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
"""vec-h-suma-trojkat — Wektory: nierówność trójkąta (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.vector_review import vector_review

_T: list[Task] = [
    Task(key="vec-h-suma-trojkat", domain="wektory", level=4, tags=["edge", "statyczna"],
             title="Wektory: nierówność trójkąta (hard)",
             prompt=(
                 "Dwa wektory mają długości 3 i 5. Jaki może być zakres długości ich sumy "
                 "i różnicy? Uzasadnij."
             ),
             max_tokens=500,
             evaluator=vector_review(must_have([
                 ["2", "8", "od 2 do 8"],
                 ["nierówność trójkąta", "nierownosc trojkata", "triangle inequality", "trójkąta"],
                 ["przeciwn", "przeciwne", "różnic", "roznicy"],
                 ["zgodne", "ten sam kierunek", "współliniow", "wspolliniow"],
             ]), 'range'),
             solution=(
                 "Długość sumy mieści się w zakresie OD 2 DO 8 (|3−5| ≤ |a+b| ≤ 3+5) — to "
                 "NIERÓWNOŚĆ TRÓJKĄTA. Maksimum jest przy wektorach ZGODNYCH (ten sam kierunek "
                 "i zwrot), minimum — gdy są PRZECIWNE. Dla RÓŻNICY |a−b| zakres jest ten sam, "
                 "tylko role się zamieniają: minimum przy zgodnych, maksimum przy przeciwnych."
             ),
             expect="""|a+b| ∈ [2, 8]; max przy zgodnych, min przy przeciwnych (nierówność trójkąta).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zgodne, ten sam kierunek, współliniow, wspolliniow.""")
]


def fill() -> None:
    register(_T)
