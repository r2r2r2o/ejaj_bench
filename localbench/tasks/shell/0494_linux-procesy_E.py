# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-procesy
# verifier_kind=consistency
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
"""linux-procesy — Linux: procesy i sygnały

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-procesy", domain="linux", level=2, lang="pl", title="Linux: procesy i sygnały",
         prompt=("Czym różni się `kill -15` od `kill -9`? Kiedy użyć którego i dlaczego `-9` bywa szkodliwe? "
                 "Maksymalnie 3 zdania."),
         max_tokens=350,
         evaluator=kw([("sigterm", ["sigterm", "sygnał 15", "sygnal 15", "grzeczn", "prosi proces", "można przechwyc"]),
                       ("sigkill", ["sigkill", "sygnał 9", "sygnal 9", "natychmiast", "nie można przechwyc", "tward"]),
                       ("szkoda -9", ["zwolnien", "zasob", "lock", "czyszczen", "niedokończon", "niedokonczon"])]),
         expect="-15 (SIGTERM) prosi proces o zakończenie — proces może posprzątać i wyjść. -9 (SIGKILL) zabija "
                "natychmiast, bez możliwości przechwycenia; szkodliwe, bo może zostawić locki, pliki tymczasowe "
                "i niedokończone transakcje.")
]


def fill() -> None:
    register(_T)
