# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fiz-u-rakieta-relatywistyczna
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
"""fiz-u-rakieta-relatywistyczna — Fizyka: rakieta o stałym ciągu a prędkość światła (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fiz-u-rakieta-relatywistyczna", domain="fizyka", level=6,
             title="Fizyka: rakieta o stałym ciągu a prędkość światła (U)",
             prompt=(
                 "Rakieta ma stałe przyspieszenie własne 1 g (odczuwane przez załogę) i leci "
                 "coraz szybciej. Naiwny rachunek „v = g·t” po roku daje około 100% prędkości "
                 "światła, a po dwóch latach 200%. Wyjaśnij, dlaczego tak być nie może, jaka "
                 "wielkość naprawdę rośnie liniowo, i jak obliczyć prędkość względem Ziemi po "
                 "czasie zmierzonym przez załogę."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["asymptot", "dąży", "dazy", "zbliża", "zbliza", "nigdy nie osi", "nie przekrocz"],
                 ["tanh", "hiperboliczn", "artanh", "rapidity", "pośpiech", "pospiech"],
                 ["czas własny", "czas wlasny", "czasem własnym", "czasem wlasnym", "tau", "τ"],
             ]),
             solution=(
                 "Klasyczne `v = g·t` jest nierelatywistyczne — przy dużych prędkościach PRĘDKOŚĆ "
                 "NIE MOŻE osiągnąć ani przekroczyć `c`; wynik DĄŻY do `c` ASYMPTOTYCZNIE i nigdy "
                 "jej nie przegoni. Liniowo z czasem własnym rośnie parametr "
                 "pośpiechu (ang. rapidity), a nie prędkość. Poprawny rachunek: dla stałego "
                 "przyspieszenia własnego `a` i CZASU WŁASNEGO załogi `τ` prędkość względem Ziemi "
                 "to `v = c·tanh(a·τ/c)`. Stąd po roku czasu WŁASNEGO załogi: `a·τ/c ≈ 1,03`, "
                 "więc `v ≈ 0,77 c` — a nie 100%. Dylatacja czasu sprawia, że ZIEMIA mierzy inny, "
                 "dłuższy czas niż ZEGAR ZAŁOGI: `t = (c/a)·sinh(a·τ/c)`. Efekt LORENTZA: długość "
                 "kontraktuje, masa relatywistyczna rośnie — ale prędkość zawsze pozostaje poniżej c."
             ),
             expect="Prędkość dąży asymptotycznie do c i nigdy jej nie przekracza; liniowo rośnie "
                    "rapidity; v = c·tanh(a·τ/c), czas własny załogi vs czas Ziemi (dylatacja).")
]


def fill() -> None:
    register(_T)
