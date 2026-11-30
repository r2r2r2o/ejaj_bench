# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fiz-v-spadek-z-oporem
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
"""fiz-v-spadek-z-oporem — Fizyka: spadek z oporem powietrza (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fiz-v-spadek-z-oporem", domain="fizyka", level=5,
             tags=["edge"],
             title="Fizyka: spadek z oporem powietrza (V)",
             prompt=(
                 "Ciało spada z dużej wysokości. Bez oporu prędkość rosłaby bez końca; w powietrzu "
                 "zatrzymuje się na pewnej wartości. Wyjaśnij, dlaczego tak się dzieje, jaka siła "
                 "o tym decyduje i jak zmienia się przyspieszenie w czasie spadku."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["opór", "opor", "oporu powietrza", "opor powietrza"],
                 ["prędkości granicznej", "predkosci granicznej", "prędkość graniczn", "predkosc graniczn",
                  "terminal"],
                 ["proporcjonaln", "v^2", "v²", "kwadrat", "rośnie z prędkością", "rosnie z predkoscia",
                  "zależy od prędkości", "zalezy od predkosci"],
                 ["siła wypadkowa", "siła wypadkow", "wypadkowa", "równoważy", "rownowazy",
                  "równowag", "rownowag"],
             ]),
             solution=(
                 "W powietrzu działa OPÓR POWIETRZA rosnący z prędkością (w przybliżeniu jak v²). "
                 "Na początku przeważa ciężkość, więc ciało przyspiesza, ale im szybciej leci, tym "
                 "większy OPÓR — siła wypadkowa Maleje, więc PRZYSPIESZENIE też maleje i dąży do "
                 "ZERA. Gdy opór zrówna się z ciężkością, siły się RÓWNOWAŻĄ i ciało leci dalej ze "
                 "stałą PRĘDKOŚCIĄ GRANICZNĄ (terminal velocity) — nie przyspiesza już wcale. "
                 "Kluczowe: prędkość nie „zatrzymuje się”, tylko przestaje rosnąć; przyspieszenie "
                 "spada do zera, a nie prędkość."
             ),
             expect="""Opór powietrza rośnie z prędkością; przyspieszenie maleje do zera przy równowadze sił; prędkość dąży do prędkości granicznej.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: siła wypadkowa, siła wypadkow, wypadkowa, równoważy, rownowazy, równowag, rownowag.""")
]


def fill() -> None:
    register(_T)
