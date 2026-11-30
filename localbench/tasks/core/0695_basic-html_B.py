# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-html
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1000,"typ":"string","wynik_pole":"wynik"}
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
"""basic-html — Wiedza: HTML — podstawy

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-html", domain="wiedza", level=1, lang="pl", title="Wiedza: HTML — podstawy",
         prompt=("Co robi znacznik `<head>` w HTML i czym różni się od `<header>`? Dwa zdania."),
         max_tokens=250, evaluator=kw([("meta", ["meta", "metadan", "tytuł", "tytul", "style", "skrypt", "nie wyświetla"]),
                                       ("header", ["sekcj", "nagłówek", "naglowek", "treści", "tresci", "widoczn"])]),
         expect="<head> zawiera metadane (tytuł, style, skrypty) niewidoczne w treści; <header> to widoczny "
                "nagłówek sekcji/strony.")
]


def fill() -> None:
    register(_T)
