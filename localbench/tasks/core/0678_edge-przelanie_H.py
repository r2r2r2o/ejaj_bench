# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=edge-przelanie
# verifier_kind=consistency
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
"""edge-przelanie — Zagadka: przelewanie wody

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="edge-przelanie", domain="logika", level=4, lang="pl", tags=["edge"],
         title="Zagadka: przelewanie wody",
         prompt=("Masz naczynia 3 l i 5 l oraz nieograniczone źródło wody. Jak odmierzyć dokładnie 4 l? "
                 "Podaj sekwencję kroków (minimalną liczbę przelewań)."),
         max_tokens=400,
         evaluator=kw([("napelnij 5", ["5l", "pięć", "piec", "5 l"]), ("przelej do 3", ["3l", "trzy", "3 l"]),
                       ("wylej 3", ["wylej", "odlej", "pust"]), ("przelej 2", ["2 l", "2l", "dwa"]),
                       ("uzupełnij 5", ["uzupełnij", "uzupelnij", "napełnij", "napelnij", "dolej"])]),
         expect="1) napełnij 5 l; 2) przelej z 5 do 3 (zostaje 2 l w 5); 3) wylej 3 l; 4) przelej 2 l z 5 do 3 "
                "(w 3 jest 2 l, w 5 pusto); 5) napełnij 5 l; 6) dolej z 5 do 3 (brakuje 1 l) → w 5 zostają 4 l.")
]


def fill() -> None:
    register(_T)
