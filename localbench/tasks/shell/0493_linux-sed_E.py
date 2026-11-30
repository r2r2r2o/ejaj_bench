# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-sed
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
"""linux-sed — Linux: sed — zamiana w pliku

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-sed", domain="linux", level=2, lang="pl", title="Linux: sed — zamiana w pliku",
         prompt=("Zamień w pliku `conf.ini` wszystkie wystąpienia `localhost` na `0.0.0.0`, zapisując zmiany "
                 "bezpośrednio w pliku, z kopią zapasową `.bak`. Podaj polecenie i wyjaśnij flagę `-i` (1 zdanie)."),
         max_tokens=350,
         evaluator=kw([("sed", ["sed"]), ("in-place", ["-i"]), ("backup", [".bak", "backup", "kopi"]),
                       ("zamiana globalna", ["/g", "globaln", "wszystkie wystąpienia", "wszystkie wystapienia"])]),
         expect="sed -i.bak 's/localhost/0.0.0.0/g' conf.ini  — flaga -i modyfikuje plik w miejscu (sufiks tworzy kopię).")
]


def fill() -> None:
    register(_T)
