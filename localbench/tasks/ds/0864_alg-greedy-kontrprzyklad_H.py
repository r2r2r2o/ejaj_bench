# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=alg-greedy-kontrprzyklad
# verifier_kind=consistency
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""alg-greedy-kontrprzyklad — Pułapka: algorytm zachłanny nie jest optymalny

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _greedy(text: str) -> tuple[float, str]:
    import re

    body = text or ""
    if len(body.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    greedy = re.search(r"zach[łl]ann\w*\s*[:=]?\s*3\b", body, re.I)
    opt = re.search(r"optymaln\w*\s*[:=]?\s*2\b", body, re.I)
    if greedy and opt:
        return 1.0, "poprawnie: zachłanny 3 monety, optymalnie 2"
    if re.search(r"zach[łl]ann\w*\s*[:=]?\s*2\b", body, re.I):
        return 0.0, "błędnie: zachłanny wydaje 4+1+1, czyli 3 monety"
    return 0.0, "oczekiwano: zachłanny 3, optymalny 2"

_T: list[Task] = [
    Task(key="alg-greedy-kontrprzyklad", domain="algorytmy", level=4, lang="pl", tags=["edge"],
         title="Pułapka: algorytm zachłanny nie jest optymalny",
         prompt=("Wydajemy 6 jednostek monetami {1, 3, 4}. Ile monet da algorytm zachłanny (największe "
                 "najpierw), a ile wynosi rozwiązanie optymalne? Format: `zachłanny: X, optymalny: Y`."),
         max_tokens=500,
         evaluator=lambda t, _=(""): _greedy(t),
         expect="zachłanny: 3 (4+1+1), optymalny: 2 (3+3) — zachłanny nie jest optymalny dla tego zbioru.")
]


def fill() -> None:
    register(_T)
