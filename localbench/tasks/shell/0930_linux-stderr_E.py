# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-stderr
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""linux-stderr — Linux: przekierowania strumieni

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-stderr", domain="linux", level=2, lang="pl",
         title="Linux: przekierowania strumieni",
         prompt=("Wyjaśnij, co robi `2>&1` i jakie znaczenie ma kolejność w `cmd > out.log 2>&1`. "
                 "Format: dwa zdania."),
         max_tokens=350,
         evaluator=kw([("2>&1", ["2>&1", "stderr na stdout", "błędy na standardowe wyjście",
                                 "bledy na standardowe wyjscie", "deskryptor 2"]),
                       ("kolejność", ["kolejno", "najpierw", "przed", "najpierw przekierowanie",
                                      "duplikuje", "kopiuje deskryptor"])]),
         expect="`2>&1` kieruje stderr tam, gdzie w danej chwili wskazuje stdout. Kolejność ma znaczenie: "
                "najpierw `> out.log` ustawia stdout, więc `2>&1` duplikuje go do tego samego pliku.")
]


def fill() -> None:
    register(_T)
