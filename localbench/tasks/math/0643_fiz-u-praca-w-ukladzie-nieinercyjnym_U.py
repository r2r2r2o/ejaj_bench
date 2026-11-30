# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fiz-u-praca-w-ukladzie-nieinercyjnym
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""fiz-u-praca-w-ukladzie-nieinercyjnym — Fizyka: praca w układzie, który nie jest inercjalny (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fiz-u-praca-w-ukladzie-nieinercyjnym", domain="fizyka", level=6,
             tags=["edge"],
             title="Fizyka: praca w układzie, który nie jest inercjalny (U)",
             prompt=(
                 "W wagonie przyspieszającym poziomo wisi na nitce kulka. Pasażer twierdzi, że "
                 "na kulkę działa siła odśrodkowa w tył, więc nitka odchyla się do tyłu. Fizyk "
                 "stojący na peronie mówi, że żadnej takiej siły nie ma. Wyjaśnij oba opisy, "
                 "wskaż, który jest „prawdziwy”, i policz kąt odchylenia."
             ),
             max_tokens=1200,
             evaluator=must_have([
                 ["bezwładn", "bezwladn", "inercjaln", "nieinercjaln", "układzie odniesienia",
                  "ukladzie odniesienia"],
                 ["siła pozorn", "sila pozorn", "pozorn", "fikcyj", "bezwładnoś", "bezwladnos"],
                 ["nitk", "napin", "napięci", "napieci", "składow", "skladow"],
                 ["arctan", "tg", "tan", "a/g", "a / g", "g·tg", "kąt", "kat"],
                 ["równowag", "rownowag", "wypadkow", "wypadkow", "pozorny"],
             ]),
             solution=(
                 "Opis na PERONIE jest w układzie INERCJALNYM i jest „prawdziwy”: na kulkę "
                 "działają tylko ciężkość i NAPIĘCIE NITKI. Kulka przyspiesza razem z wagonem, "
                 "więc wypadkowa tych dwóch sił jest pozioma i równa `m·a` — dlatego nitka "
                 "odchyla się DO TYŁU względem wagonu (składowa pozioma NAPINĘCIA daje "
                 "przyspieszenie). W opisie PASAŻERA, w układzie NIEINERCJALNYM, trzeba dodać "
                 "SIŁĘ POZORNĄ (bezwładności) `−m·a`, i wtedy kulka jest w RÓWNOWADZE (wypadkowa "
                 "zerowa) — stąd wrażenie „siły do tyłu”. Obie relacje są poprawne, ale siła "
                 "POZORNA istnieje tylko w nieinercjalnym opisie; nie ma źródła w żadnym "
                 "oddziaływaniu. Kąt: `tg θ = a/g`, czyli `θ = ARCTAN(a/g)` — dla `a = g/2` to "
                 "około 26,6°, a dla `a = g` — 45°."
             ),
             expect="""Peron: inercjalny, tylko ciężkość i naciąg; pasażer: siła pozorna/bezwładności i równowaga; kąt arctan(a/g).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nitk, napin, napięci, napieci, składow, skladow.""")
]


def fill() -> None:
    register(_T)
