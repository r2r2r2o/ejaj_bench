# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=edge-falsy-zero
# verifier_kind=consistency
# execution_requirement=always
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
"""edge-falsy-zero — Edge case: falsy zero w JS

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw
from localbench.tasks._internal.shard07_review import zero_fallback

_T: list[Task] = [
    Task(key="edge-falsy-zero", domain="javascript", level=4, lang="pl", tags=["edge"],
         title="Edge case: falsy zero w JS",
         prompt=("Funkcja `getCount(cfg)` ma zwrócić `cfg.count`, a jeśli brak — 0. Dlaczego `return cfg.count || 10` "
                 "jest błędne, gdy count może być 0? Podaj poprawną wersję z `??`.\nKod w ```js."),
         max_tokens=350,
         evaluator=zero_fallback(kw([("falsy", ["falsy", "0 jest", "zero jest", "0 ||", "traktuje 0", "0 jako brak", "0 jako falsy"]),
                       ("nullish", ["??", "null", "undefined"]), ("poprawka", ["cfg.count ??", "count ??"])])),
         expect="`||` traktuje 0 jako falsy i zwraca 10. Poprawnie: `return cfg.count ?? 0;`")
]


def fill() -> None:
    register(_T)
