# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=js-pulapka-parseint
# verifier_kind=consistency
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""js-pulapka-parseint — Edge case: parseInt i sort

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="js-pulapka-parseint", domain="javascript", level=2, lang="pl", tags=["edge"],
         title="Edge case: parseInt i sort",
         prompt=("Dlaczego `[10, 9, 1].sort()` daje `[1, 10, 9]`? Podaj poprawne sortowanie liczb i wytłumacz "
                 "`parseInt('08')` vs `parseInt('08', 10)` w jednym zdaniu.\nKod w ```js."),
         max_tokens=550,
         evaluator=kw([("string sort", ["string", "leksykograf", "tekstow", "alfabetycz", "porównuj", "porownuj"]),
                       ("comparator", ["(a, b) => a - b", "a - b", "a-b", "comparator", "compar"]),
                       ("parseInt radix", ["radix", "podstaw", "10", "ósemk", "osemk", "dziesi"])]),
         expect="`sort()` bez komparatora porównuje stringi (leksykograficznie), więc '10' < '9'. Poprawnie: "
                "`sort((a,b) => a - b)`. `parseInt('08')` bez radixu w nowoczesnym JS daje 8 (ES5+ wymusza 10), "
                "ale zawsze warto podawać radix: `parseInt('08', 10)`.")
]


def fill() -> None:
    if not _T[0].solution:
        _T[0].solution = "`sort()` porównuje teksty, więc '10' jest przed '9'; liczby sortujemy przez `(a,b) => a-b`. W nowoczesnym JS `parseInt('08')` i `parseInt('08', 10)` dają 8. Bez radixu rozpoznawany jest prefiks 0x jako szesnastkowy, w innych przypadkach stosowana jest dziesiątka; jawny radix 10 usuwa niejasność."
    register(_T)
