# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-u-baza-zmiana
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
"""vec-u-baza-zmiana — Wektory: współrzędne w innej bazie (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.vector_review import vector_review

_T: list[Task] = [
    Task(key="vec-u-baza-zmiana", domain="wektory", level=6, tags=["statyczna"],
             title="Wektory: współrzędne w innej bazie (ultra hard)",
             prompt=(
                 "Wektor ma współrzędne (2, 1) w bazie standardowej. Jak znaleźć jego "
                 "współrzędne w bazie złożonej z wektorów (1,1) i (1,−1)? Opisz metodę."
             ),
             max_tokens=700,
             evaluator=vector_review(must_have([
                 ["układ równań", "uklad rownan", "rozwiąż", "rozwiaz", "niewiadom"],
                 ["macierz", "macierzy", "odwrotn", "odwrotność"],
                 ["a(1,1)", "α", "alfa", "współczynnik", "wspolczynnik"],
                 ["b(1,−1)", "beta", "β", "drugi współczynnik"],
                 ["3/2", "1,5", "półtora", "poltora"],
                 ["1/2", "0,5", "połow", "polow"],
             ]), 'basis'),
             solution=(
                 "Trzeba rozwiązać UKŁAD RÓWNAŃ: (2,1) = α(1,1) + β(1,−1). Z pierwszej "
                 "współrzędnej α + β = 2, z drugiej α − β = 1. Dodając: 2α = 3, więc α = 3/2 "
                 "(1,5), a β = 1/2 (0,5). Formalnie to mnożenie przez MACIERZ odwrotną bazy. "
                 "Współrzędne w nowej bazie to (3/2, 1/2)."
             ),
             expect="""Układ α+β=2, α−β=1 → (α, β) = (3/2, 1/2); formalnie macierz odwrotna bazy.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: układ równań, uklad rownan, rozwiąż, rozwiaz, niewiadom.""")
]


def fill() -> None:
    register(_T)
