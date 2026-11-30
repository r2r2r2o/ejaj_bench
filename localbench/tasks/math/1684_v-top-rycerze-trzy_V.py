# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=v-top-rycerze-trzy
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""v-top-rycerze-trzy — Logika: trzej wyspiarze (rycerz/łotr) — kto kłamie?

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="v-top-rycerze-trzy", domain="logika", level=5,
             title="Logika: trzej wyspiarze (rycerz/łotr) — kto kłamie?",
             prompt=(
                 "Na wyspie rycerze zawsze mówią prawdę, a łotrzy zawsze kłamią. "
                 "Trzy osoby: A, B, C.\n"
                 "A mówi: „B jest łotrem”.\n"
                 "B mówi: „A i C są tego samego typu”.\n"
                 "C mówi: „A jest łotrem”.\n"
                 "Ustal typ każdej osoby. Odpowiedz dokładnie w formacie:\n"
                 "A: <rycerz|łotr>, B: <rycerz|łotr>, C: <rycerz|łotr>"
             ),
             max_tokens=400,
             evaluator=must_have([
                 ["a: rycerz"],
                 ["b: łotr"],
                 ["c: łotr"],
             ]),
             expect="A: rycerz, B: łotr, C: łotr. Sprawdzenie wszystkich 8 kombinacji "
                    "daje dokładnie jedno rozwiązanie: A mówi prawdę (B jest łotrem), "
                    "B kłamie (A i C NIE są tego samego typu — A rycerz, C łotr — zgadza się), "
                    "C kłamie (A NIE jest łotrem).",
             solution="A: rycerz, B: łotr, C: łotr",
             forbid_in_code=["nie wiem", "niespójne"])
]


def fill() -> None:
    register(_T)
