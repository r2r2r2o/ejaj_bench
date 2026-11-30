# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=js-promise-all
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""js-promise-all — JS: Promise.all vs allSettled

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="js-promise-all", domain="javascript", level=2, lang="pl", title="JS: Promise.all vs allSettled",
         prompt=("Czym różni się `Promise.all` od `Promise.allSettled`? Co się dzieje, gdy jedna obietnica "
                 "zostanie odrzucona? Maksymalnie 3 zdania."),
         max_tokens=350,
         evaluator=kw([("all przerywa", ["odrzuc", "reject", "błąd", "blad", "przeryw", "fail"]),
                       ("allSettled zbiera", ["wszystk", "status", "fulfilled", "rejected", "settled"]),
                       ("użycie", ["wszystkie", "niezależn", "niezalezn", "część", "czesc"])]),
         expect="`Promise.all` odrzuca natychmiast przy pierwszym błędzie (pozostałe wyniki przepadają). "
                "`Promise.allSettled` czeka na wszystkie i zwraca status każdej. AllSettled używaj, gdy częściowe "
                "sukcesy są OK.")
]


def fill() -> None:
    if not _T[0].solution:
        _T[0].solution = '`Promise.all` odrzuca natychmiast przy pierwszym błędzie (pozostałe wyniki przepadają). `Promise.allSettled` czeka na wszystkie i zwraca status każdej. AllSettled używaj, gdy częściowe sukcesy są OK.'
    register(_T)
