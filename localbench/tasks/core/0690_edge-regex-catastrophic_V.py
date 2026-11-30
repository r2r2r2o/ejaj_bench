# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=edge-regex-catastrophic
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
"""edge-regex-catastrophic — Edge case: catastrophic backtracking

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="edge-regex-catastrophic", domain="programowanie", level=5, lang="pl", tags=["edge"],
         title="Edge case: catastrophic backtracking",
         prompt=("Wyrażenie `^(a+)+$` na stringu 'aaaa...a!' (30 znaków a i wykrzyknik) działa bardzo długo. "
                 "Wyjaśnij dlaczego (1 zdanie) i podaj bezpieczniejszy wzorzec o tym samym celu."),
         max_tokens=450,
         evaluator=kw([("backtracking", ["backtrack", "wstecz", "wykładnicz", "wykladnicz", "2^n", "kombinac"]),
                       ("poprawka", ["^a+$", "bez zagnieżdż", "bez zagniezdz", "atomic", "possessive", "[a]+", "\\Aa+\\Z"])]),
         expect="Zagnieżdżone kwantyfikatory (a+)+ powodują wykładniczy backtracking przy braku dopasowania. "
                "Bezpieczniej: `^a+$` (bez zagnieżdżenia) — dla pytania „tylko same 'a'” to wystarcza.")
]


def fill() -> None:
    register(_T)
