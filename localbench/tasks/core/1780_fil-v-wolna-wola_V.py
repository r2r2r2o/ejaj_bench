# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fil-v-wolna-wola
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""fil-v-wolna-wola — Metafizyka: wolna wola a determinizm

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fil-v-wolna-wola", domain="filozofia", level=5,
             title="Metafizyka: wolna wola a determinizm",
             prompt=(
                 "Sformułuj „dylemat wolnej woli” jako układ trzech twierdzeń, z których "
                 "każde wydaje się prawdziwe, a razem są sprzeczne. Nazwij trzy znane "
                 "stanowiska i powiedz, które twierdzenie odrzuca każde z nich."
             ),
             max_tokens=600,
             evaluator=must_have([["determinizm"], ["wolna wola", "wolnej woli"],
                                  ["niezgodn", "niekompatybiln", "nie da się pogodzić", "nie da sie pogodzic"],
                                  ["kompatybilizm"], ["libertarianizm"], ["twardy determinizm"]]),
             solution="TRYLEMAT: determinizm jest prawdziwy; wolna wola istnieje; oraz determinizm i wolna wola są NIEZGODNE. Kompatybilizm odrzuca niezgodność, libertarianizm odrzuca determinizm, a twardy determinizm odrzuca wolną wolę.",
             expect="Determinizm, wolna wola, ich niezgodność: kompatybilizm odrzuca trzecią tezę, libertarianizm pierwszą, twardy determinizm drugą.")
]


def fill() -> None:
    register(_T)
