# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-v-kat-vs-orientacja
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
"""vec-v-kat-vs-orientacja — Wektory: kąt a orientacja (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vec-v-kat-vs-orientacja", domain="wektory", level=5, tags=["statyczna"],
             title="Wektory: kąt a orientacja (very hard)",
             prompt=(
                 "Dwa wektory w R² i R³ — czym różni się informacja o kącie? Kiedy kąt nie "
                 "wystarcza i czego brakuje?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["0", "180", "od 0 do 180", "zakres"],
                 ["znak", "zorientowan", "orientacj", "skrętnoś", "skretnos"],
                 ["iloczyn wektorowy", "wektorowy", "cross", "wyznacznik"],
                 ["prawo", "lewoskrętn", "lewoskretn", "prawoskrętn", "prawoskretn"],
                 ["cos", "cosinus", "kąt bez znaku", "kat bez znaku"],
             ]),
             solution=(
                 "Iloczyn skalarny daje kąt z zakresu OD 0 DO 180° i zawsze BEZ ZNAKU, bo cosinus "
                 "jest parzysty — nie odróżnia obrotu w lewo od obrotu w prawo. W R² informację "
                 "o ZORIENTOWANIU niesie WYZNACZNIK (2D odpowiednik iloczynu wektorowego), a w R³ "
                 "— ILOCZYN WEKTOROWY: jego zwrot mówi, czy układ jest PRAWOSKRĘTNY czy "
                 "LEWOSKRĘTNY. Dlatego sam kąt nie wystarcza, gdy ważny jest SKRĘTNOŚĆ."
             ),
             expect="""Kąt z cosinusa jest w [0,180] i bez znaku; orientację daje wyznacznik/iloczyn wektorowy.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: 0, 180, od 0 do 180, zakres, prawo, lewoskrętn, lewoskretn, prawoskrętn, prawoskretn.""")
]


def fill() -> None:
    register(_T)
