# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-lookahead-json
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""rx-lookahead-json — Pułapka: regex a JSON

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw
import json

_T: list[Task] = [
    Task(key="rx-lookahead-json", domain="regex", level=3, lang="pl", title="Pułapka: regex a JSON",
         prompt=("Dlaczego parsowanie JSON-a wyrażeniem regularnym jest złym pomysłem? Podaj dwa konkretne "
                 "przypadki, w których regex zawodzi, i jedno poprawne podejście."),
         max_tokens=1000,
         evaluator=kw([("zagnieżdżenie", ["zagnieżdż", "zagniezdz", "nested", "poziom", "rekuren"]),
                       ("napisy/cytaty", ["cudzysł", "cudzysl", "string", "escape", "znak w znaku", "\\\"", "wewnątrz napisu"]),
                       ("poprawne podejście", ["json.loads", "parser", "parsow", "json library", "bibliotek", "deserializ"])]),
         expect="Regex nie obsługuje rekurencyjnych struktur (dowolne zagnieżdżenie) ani poprawnie napisów "
                "z escapowanymi cudzysłowami/klamerami w środku. Poprawnie: prawdziwy parser (`json.loads`).")
]


def fill() -> None:
    register(_T)
