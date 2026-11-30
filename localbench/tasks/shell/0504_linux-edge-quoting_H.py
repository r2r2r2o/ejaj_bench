# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-edge-quoting
# verifier_kind=consistency
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""linux-edge-quoting — Edge case: cytowanie i word splitting

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-edge-quoting", domain="linux", level=4, lang="pl", tags=["edge"],
         title="Edge case: cytowanie i word splitting",
         prompt=("Dlaczego `for f in $lista` psuje nazwy ze spacjami, a `for f in \"$lista\"` też nie działa "
                 "poprawnie? Jak poprawnie iterować po nazwach plików w bashu? Podaj poprawny fragment kodu "
                 "w ```bash."),
         max_tokens=550,
         evaluator=kw([("word splitting", ["word splitting", "rozdziel", "spacj", "ifn", "ifs"]),
                       ("cudzysłow", ["cudzysłow", "cudzyslow", "quotes", "\"$f\""]),
                       ("null glob / tablica", ["nullglob", "tablic", "array", "find -print0", "mapfile", "-print0"])]),
         expect="Bez cudzysłowów bash dzieli wartość po IFS (spacje), więc nazwa ze spacją rozpada się na kawałki. "
                "Cudzysłów wokół całej zmiennej z listą daje jeden element. Poprawnie: tablica (`mapfile -d '' -t arr < <(find ... -print0)`) "
                "i `for f in \"${arr[@]}\"`, albo `find ... -print0 | while IFS= read -r -d '' f`.")
]


def fill() -> None:
    register(_T)
