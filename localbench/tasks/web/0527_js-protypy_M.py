# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=js-protypy
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""js-protypy — JS: prototypy i class

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="js-protypy", domain="javascript", level=3, lang="pl", title="JS: prototypy i class",
         prompt=("Dlaczego dodawanie metody do `Array.prototype` jest ryzykowne? Podaj dwa konkretne problemy "
                 "(`for...in`, kolizje z natywnymi). Maksymalnie 3 zdania."),
         max_tokens=400,
         evaluator=kw([("for in", ["for...in", "for in", "enumerab", "wyliczal"]),
                       ("kolizja", ["kolizj", "nadpis", "konflikt", "przyszł", "przyszl", "spec"]),
                       ("globalny", ["globaln", "wszystk", "każd", "kazd", "wszystkich tablic"])]),
         expect="Metoda staje się wyliczalna w `for...in` po wszystkich tablicach (psuje cudzy kod). Może nadpisać "
                "istniejącą/natwną metodę lub wejść w kolizję z przyszłą wersją języka. Działa globalnie na każdą tablicę.")
]


def fill() -> None:
    if not _T[0].solution:
        _T[0].solution = 'Metoda staje się wyliczalna w `for...in` po wszystkich tablicach (psuje cudzy kod). Może nadpisać istniejącą/natwną metodę lub wejść w kolizję z przyszłą wersją języka. Działa globalnie na każdą tablicę.'
    register(_T)
