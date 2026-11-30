# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=csv-h-separator-locale
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""csv-h-separator-locale — CSV: separator a locale Excela (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="csv-h-separator-locale", domain="csv", level=4, tags=["edge", "statyczna"],
             title="CSV: separator a locale Excela (hard)",
             prompt=(
                 "Ten sam eksport z systemu wygląda inaczej na dwóch stanowiskach: u jednego "
                 "kolumny rozdziela przecinek, u drugiego średnik, a liczby mają inny separator "
                 "dziesiętny. Jak rozpoznać format i jak czytać bezpiecznie?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["średnik", "srednik", "delimiter", "separator"],
                 ["locale", "ustawien regionalnych", "ustawieniach regionalnych", "excel", "windows"],
                 ["csv.sniffer", "sniffer", "wykry", "wykryw", "wykryj", "detekcj"],
                 ["decimal", "przecinek dziesiętny", "kropka dziesiętna", "sep=',',", "sep=\";\"",
                  "parametr separator"],
             ]),
             solution=(
                 "Excel w locale z przecinkiem dziesiętnym zapisuje CSV ze średnikiem jako "
                 "separatorem kolumn (inaczej przecinek rozjechałby kolumny). Format zależy więc "
                 "od locale zapisującego. Rozpoznanie: `csv.Sniffer` albo sprawdzenie pierwszej "
                 "linii. Bezpieczne czytanie: podać jawnie `delimiter` oraz `decimal`, zamiast "
                 "polegać na domyślnych ustawieniach."
             ),
             expect="""Średnik zamiast przecinka wynika z locale; podaj delimiter i decimal jawnie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: csv.sniffer, sniffer, wykry, wykryw, wykryj, detekcj.""")
]


def fill() -> None:
    register(_T)
