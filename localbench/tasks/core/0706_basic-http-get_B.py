# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-http-get
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""basic-http-get — Programowanie: GET vs POST

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-http-get", domain="programowanie", level=1, lang="pl", title="Programowanie: GET vs POST",
         prompt="Czym różni się GET od POST w HTTP? Podaj dwie różnice (jedna na linię).",
         max_tokens=450, evaluator=kw([("parametry w url", ["url", "query", "parametr"]),
                                        ("ciało/bezpieczeństwo", ["ciało", "cialo", "body", "idempot", "cache", "widoczn"])]),
         expect="GET: parametry w URL, idempotentny, może być cache'owany. POST: dane w ciele, zwykle nieidempotentny, "
                "przeznaczony do tworzenia/zmiany.")
]


def fill() -> None:
    register(_T)
